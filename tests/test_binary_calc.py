import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from binary_calc import calculate,format_binary,parse_binary
class BinaryTests(unittest.TestCase):
 def test_arithmetic(self): self.assertEqual(calculate("add","1010","11"),"1101"); self.assertEqual(calculate("subtract","1000","11"),"101")
 def test_validation(self):
  for value in ("", "102"):
   with self.assertRaises(ValueError): parse_binary(value)
  with self.assertRaises(ValueError): calculate("subtract","1","10")
if __name__=="__main__": unittest.main()
