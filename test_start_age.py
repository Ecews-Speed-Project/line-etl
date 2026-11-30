import unittest,json,tempfile
from pathlib import Path
from openpyxl import Workbook
from age_values import apply_start_age
from excel_to_json import convert
class StartAgeTests(unittest.TestCase):
 def test_month_band_boundaries_and_invalid_values(self):
  for months,expected in [(0,0),(11,0),(12,1),(23,1),(24,2),(35,2),(36,3),(47,3),(48,4),(59,4),(' 24 ',2),(60,99),(-1,99),(None,99),('bad',99),(12.5,99),(True,99),('NaN',99)]:
   with self.subTest(months=months):self.assertEqual(apply_start_age(dict(Ageinmonths=months,Ageatstartofart=99))['Ageatstartofart'],expected)
 def test_downloaded_json_and_original_copy(self):
  with tempfile.TemporaryDirectory() as folder:
   p=Path(folder);book=Workbook();sheet=book.active;sheet.append(['Ageinmonths','Ageatstartofart']);sheet.append([23,9]);book.save(p/'source.xlsx');book.close()
   convert(p/'source.xlsx',p/'out.json',original_destination=p/'original.json')
   self.assertEqual(json.loads((p/'out.json').read_text())['records'][0]['data']['Ageatstartofart'],1)
   self.assertEqual(json.loads((p/'original.json').read_text())['records'][0]['data']['Ageatstartofart'],9)
