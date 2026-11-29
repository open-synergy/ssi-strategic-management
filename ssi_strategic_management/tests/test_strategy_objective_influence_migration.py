# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import importlib.util
import os

from odoo_yaml_test import YamlTransactionCase

from odoo.modules.module import get_module_path
from odoo.tests import tagged

MODULE = "ssi_strategic_management"
OLD_TABLE = "rel_strategy_objective_2_influence"


@tagged("post_install", "-at_install")
class TestStrategyObjectiveInfluenceMigration(YamlTransactionCase):
    """Cover the migration script of version 14.0.1.12.0.

    The script moves the old many2many links between objectives to the
    model ``strategy_objective.influence``. It is loaded from its file,
    which the YAML runner cannot do.
    """

    def setUp(self):
        """Create two objectives of one plan.

        :return: None
        """
        super().setUp()
        env = self.env
        plan_type = env["strategy_plan_type"].create(
            {
                "name": "Influence migration plan type",
                "code": "IMG%s" % env["strategy_plan_type"].search_count([]),
                "methodology": "bsc",
                "cascade_level": "department",
            }
        )
        department = env["hr.department"].create({"name": "Influence Migration Dept"})
        plan = env["strategy_plan"].create(
            {
                "title": "Influence migration plan",
                "type_id": plan_type.id,
                "date_start": "2026-01-01",
                "date_end": "2026-12-31",
            }
        )
        perspective = env.ref("ssi_strategic_management.strategy_perspective_financial")
        vals = {
            "title": "Influence migration objective",
            "plan_id": plan.id,
            "department_id": department.id,
            "perspective_id": perspective.id,
        }
        self.plan = plan
        self.source = env["strategy_objective"].create(vals)
        self.target = env["strategy_objective"].create(vals)

    def _load_script(self):
        """Load the post-migration script of version 14.0.1.12.0.

        :return: the loaded module
        """
        path = os.path.join(
            get_module_path(MODULE),
            "migrations",
            "14.0.1.12.0",
            "post-migration.py",
        )
        spec = importlib.util.spec_from_file_location(
            "ssi_strategic_management_influence_post_migration", path
        )
        script = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(script)
        return script

    def _plant_old_link(self):
        """Create the old relation table and store one link in it.

        :return: None
        """
        cr = self.env.cr
        self.env["strategy_objective"].flush()
        cr.execute(
            "CREATE TABLE IF NOT EXISTS %s ("
            "objective_id INTEGER NOT NULL "
            "REFERENCES strategy_objective(id) ON DELETE CASCADE, "
            "influenced_objective_id INTEGER NOT NULL "
            "REFERENCES strategy_objective(id) ON DELETE CASCADE, "
            "PRIMARY KEY (objective_id, influenced_objective_id))" % OLD_TABLE
        )
        cr.execute(
            "INSERT INTO %s (objective_id, influenced_objective_id) "
            "VALUES (%%s, %%s)" % OLD_TABLE,
            (self.source.id, self.target.id),
        )

    def _links(self):
        """Return the influence records between the two objectives.

        :return: recordset of ``strategy_objective.influence``
        """
        self.env["strategy_objective.influence"].invalidate_cache()
        return self.env["strategy_objective.influence"].search(
            [
                ("source_objective_id", "=", self.source.id),
                ("target_objective_id", "=", self.target.id),
            ]
        )

    def test_old_link_becomes_a_hypothesis(self):
        """Turn an old link into one hypothesis, also on a second run.

        Pure Python because of P10 and L-11: the script must be loaded
        from its file, which ``EVAL:`` cannot do.
        """
        script = self._load_script()
        self._plant_old_link()
        script.migrate(self.env.cr, "14.0.1.11.0")
        links = self._links()
        self.assertEqual(len(links), 1)
        self.assertEqual(links.status, "hypothesis")
        self.assertEqual(links.plan_id, self.plan)
        self.assertFalse(self._old_table_exists())
        self._plant_old_link()
        script.migrate(self.env.cr, "14.0.1.11.0")
        self.assertEqual(len(self._links()), 1)

    def _old_table_exists(self):
        """Tell whether the old relation table is still there.

        :return: True when the table exists
        """
        self.env.cr.execute("SELECT to_regclass(%s)", (OLD_TABLE,))
        return bool(self.env.cr.fetchone()[0])
