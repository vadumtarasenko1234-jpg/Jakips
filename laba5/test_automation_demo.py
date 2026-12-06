import os
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

from automation_demo import main


class AutomationDemoTests(unittest.TestCase):
    def run_main(self, trigger, name):
        output = StringIO()
        env = {
            "GITHUB_EVENT_NAME": trigger,
            "LABA5_NAME": name,
        }
        with patch.dict(os.environ, env, clear=True), redirect_stdout(output):
            main()
        return output.getvalue()

    def test_default_name_skips_greeting(self):
        self.assertEqual(
            self.run_main("workflow_dispatch", "Executer"),
            "Workflow trigger: workflow_dispatch\n"
            "Greeting skipped for the default name.\n",
        )

    def test_custom_name_is_greeted(self):
        self.assertEqual(
            self.run_main("workflow_dispatch", "Vadim"),
            "Workflow trigger: workflow_dispatch\nHello, Vadim!\n",
        )

    def test_schedule_reports_scheduled_task(self):
        self.assertEqual(
            self.run_main("schedule", "Executer"),
            "Workflow trigger: schedule\nScheduled task ran.\n",
        )


if __name__ == "__main__":
    unittest.main()
