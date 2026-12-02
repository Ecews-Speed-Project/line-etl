import unittest,json,tempfile,zipfile
from pathlib import Path
from openpyxl import Workbook,load_workbook
from io import BytesIO
from header_mapping import propose,standardize,TARGET
from column_types import VERIFICATION_FIELDS,TYPES,ADDITIONAL_FIELDS
from flatten_json import HEADERS,FLAT_HEADERS
from excel_to_json import convert
from upload_json import read_document
class VerificationTests(unittest.TestCase):
 def test_shared_schema_and_automatic_mapping(self):
  fields=list(VERIFICATION_FIELDS)
  mapping=propose(fields)['mapping']
  for field in fields:
   self.assertEqual(mapping[field],field)
   self.assertIn(field,HEADERS);self.assertIn(field,FLAT_HEADERS);self.assertIn(field,ADDITIONAL_FIELDS);self.assertEqual(TYPES[field],'text')
 def test_values_survive_conversion_mapping_and_upload_validation(self):
  with tempfile.TemporaryDirectory() as temp:
   p=Path(temp);book=Workbook();sheet=book.active
   fields=list(VERIFICATION_FIELDS);values=['2026-12-02','Verified','Complete','2026-12-02T09:30:00','ART;HTS','Yes','Matched'];sheet.append(fields);sheet.append(values);book.save(p/'source.xlsx');book.close()
   convert(p/'source.xlsx',p/'converted.json');raw=read_document(p/'converted.json');self.assertEqual(raw['records'][0]['data'],dict(zip(fields,values)))
   archive=standardize(p/'source.xlsx',p,propose(fields)['mapping'],allow_missing=True)
   with zipfile.ZipFile(archive) as z:
    out=json.loads(z.read('linelist.json'))['records'][0]['data']
    book=load_workbook(BytesIO(z.read('current_linelist.xlsx')),read_only=True);rows=book.active.iter_rows(values_only=True);head=next(rows);excel=dict(zip(head,next(rows)));book.close()
    for field,value in zip(fields,values):self.assertEqual(out[field],value);self.assertEqual(excel[field],value)
