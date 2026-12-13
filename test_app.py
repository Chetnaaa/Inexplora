import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from fastapi.testclient import TestClient
from api import app
from engine import extract

class Demo(unittest.TestCase):
    def test_routes(self):
        with TestClient(app) as api:
            for q,route in [('hi','Chitchat'),('weather','Out of Scope'),('clarify','Other'),
                            ('leave allowance','RAG'),('spending','SQL'),
                            ('Sales spending and travel policy','Agent')]:
                result=api.post('/ask',json={'query':q}).json()
                self.assertEqual(result['route'],route)
            self.assertEqual(result['rows'],[{'team':'Sales','travel_inr':23000}])
            self.assertIn('travel.txt',result['sources'][0]['source'])
            self.assertEqual(api.post('/ask',json={'query':''}).status_code,422)
            self.assertFalse(api.post('/ask',json={'query':'spending last year'}).json()['rows'])

    def test_formats(self):
        from docx import Document
        from openpyxl import Workbook
        from pypdf import PdfWriter
        with TemporaryDirectory() as d:
            p=Path(d)
            doc=Document()
            doc.add_paragraph('sample')
            doc.save(p/'a.docx')
            book=Workbook()
            book.active.append(['sample'])
            book.save(p/'a.xlsx')
            (p/'a.csv').write_text('sample,1')
            for ext in ['docx','xlsx','csv']:
                self.assertIn('sample',next(extract(p/f'a.{ext}'))[1])
            pdf=PdfWriter()
            pdf.add_blank_page(100,100)
            pdf.write(p/'a.pdf')
            self.assertEqual(next(extract(p/'a.pdf'))[0],'page 1')
