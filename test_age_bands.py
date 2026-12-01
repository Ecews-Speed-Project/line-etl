import unittest,tempfile,json,zipfile
from pathlib import Path
from openpyxl import Workbook,load_workbook
from age_values import age_band
from excel_to_json import convert
from header_mapping import standardize,propose
class AgeBandTests(unittest.TestCase):
 def test_all_bands(self):
  for age,expected in [(0,'Lessthan1'),(.5,'Lessthan1'),(1,'1-4yrs'),(4,'1-4yrs'),(5,'5-9yrs'),(9,'5-9yrs'),(10,'10-14yrs'),(14,'10-14yrs'),(15,'15-19yrs'),(19,'15-19yrs'),(20,'20-24yrs'),(24,'20-24yrs'),(25,'25-29yrs'),(29,'25-29yrs'),(30,'30-34yrs'),(34,'30-34yrs'),(35,'35-39yrs'),(39,'35-39yrs'),(40,'40-44yrs'),(44,'40-44yrs'),(45,'45-49yrs'),(49,'45-49yrs'),(50,'50-54yrs'),(54,'50-54yrs'),(55,'55-59yrs'),(59,'55-59yrs'),(60,'60-64yrs'),(64,'60-64yrs'),(65,'65+yrs'),(90,'65+yrs'),(None,None),(-1,None),('bad',None),('NaN',None)]:
   with self.subTest(age=age):self.assertEqual(age_band(age),expected)
 def test_json_and_mapped_excel_use_corrected_age_and_separate_current_age(self):
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp);book=Workbook();book.active.append(['Ageinmonths','Ageatstartofart','Current_Age']);book.active.append([23,9,67]);book.save(p/'source.xlsx');book.close()
   convert(p/'source.xlsx',p/'out.json');out=json.loads((p/'out.json').read_text());self.assertIn('AgeBand',out['headers']);r=out['records'][0]['data'];self.assertEqual(r['AgeBand_AtStart'],'1-4yrs');self.assertEqual(r['AgeBand'],'65+yrs')
   result=standardize(p/'source.xlsx',p,propose(['Ageinmonths','Ageatstartofart','Current_Age'])['mapping'],allow_missing=True)
   with zipfile.ZipFile(result) as archive:
    from io import BytesIO
    book=load_workbook(BytesIO(archive.read('current_linelist.xlsx')),read_only=True);rows=book.active.iter_rows(values_only=True);headers=next(rows);r=dict(zip(headers,next(rows)));self.assertEqual(r['AgeBand_AtStart'],'1-4yrs');self.assertEqual(r['AgeBand'],'65+yrs');book.close()
