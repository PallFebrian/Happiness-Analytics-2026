import unittest
from scrape_tabel_happiness import parse
from validate_happiness import validate
class ValidationTests(unittest.TestCase):
    def test_identity(self):
        d=parse('<table><tr><th>Country</th><th>Life Evaluation Score</th><th>Happiness Ranking</th></tr><tr><td>Example</td><td>7.1</td><td>1</td></tr></table>')
        self.assertTrue(validate(d,d).valid.all())
        e=d.copy(); e['Country name']='Wrong'; self.assertFalse(validate(d,e).valid.any())
