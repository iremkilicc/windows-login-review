"""Regression tests for the publication gate, not fake AppInspect execution."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT=Path(__file__).resolve().parents[1]/'work/check_appinspect_report.py'
class ReportGateTests(unittest.TestCase):
    def run_report(self,payload):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'report.json'
            path.write_text(json.dumps(payload),encoding='utf-8')
            return subprocess.run([sys.executable,str(SCRIPT),str(path)],capture_output=True,text=True)
    def report(self,*statuses):
        return {'reports':[{'groups':[{'checks':[{'result':s} for s in statuses]}]}]}
    def test_empty_report_does_not_pass(self):
        self.assertNotEqual(self.run_report({}).returncode,0)
    def test_failure_and_error_fail_even_with_success(self):
        for state in ('failure','error','future_failure','unexpected_status'):
            with self.subTest(state=state):
                self.assertNotEqual(self.run_report(self.report('success',state)).returncode,0)
    def test_manual_work_is_not_called_approval(self):
        result=self.run_report(self.report('success','warning','manual_check'))
        self.assertEqual(result.returncode,0)
        self.assertIn('Manual checks and warnings still require human review',result.stdout)
if __name__=='__main__':unittest.main()
