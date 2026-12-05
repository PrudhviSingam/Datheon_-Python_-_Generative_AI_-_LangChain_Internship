import unittest
from task3_ai_agent.logic import calculate
class TestCalc(unittest.TestCase):
 def test_math(self):self.assertEqual(calculate('2*(3+4)'),14)
 def test_reject_code(self):
  with self.assertRaises(Exception):calculate("__import__('os').system('whoami')")
if __name__=='__main__':unittest.main()
