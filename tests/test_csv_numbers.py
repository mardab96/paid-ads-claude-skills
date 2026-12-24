"""A cell these helpers cannot read must stop the run, never become another number."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
DAYS = ['2026-11-%02d' % day for day in range(1, 31)]


class CsvNumberTests(unittest.TestCase):
    def table(self, script, header, rows, good, bad, *extra):
        for cells, readable in [(c, True) for c in good] + [(c, False) for c in bad]:
            text = header + '\n' + ''.join(r + ',' + ','.join(f'"{c}"' for c in cells) + '\n' for r in rows)
            with self.subTest(script=script, cells=cells), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / 'export.csv'
                path.write_text(text, encoding='utf-8')
                result = subprocess.run([sys.executable, '-B', SCRIPTS / script, path, *extra],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, readable, result.stdout + result.stderr)
                self.assertNotIn('Traceback', result.stderr)

    def test_search_terms(self):
        good = [('1,234.56', '1,234', '0'), ('1.234,56 €', '1234', '12,50'), ('1.234', '40', '0')]
        bad = [('12٫50', '40', '0'), ('−12.50', '40', '0'), ('1.234,56', '1.234', '0')]
        header = 'Search term,Cost,Clicks,Conversions'
        self.table('ngram_terms.py', header, ['plumber'], good, bad, '--target-cpa', '50')
        self.table('wasted_spend_rank.py', header, ['plumber'], good, bad,
                   '--target-cpa', '50', '--baseline-cvr', '0.02', '--assume-closed')

    def test_anomaly_baseline(self):
        self.table('anomaly_baseline.py', 'Day,Cost,Clicks,Conversions', DAYS,
                   [('1,234.56', '1,234', '12.50'), ('1,23,456.78', '1234', '12')],
                   [('1.234,56', '1234', '12'), ('100', '1234', '12,50'), ('100', '1.234', '12')])


if __name__ == '__main__':
    unittest.main()
