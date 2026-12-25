"""Compare the transcribed ADX table with the original Python results."""
import csv
import json
import sys
from pathlib import Path

names = {
    'baseline': 'five followed by success',
    'boundary': 'success outside schedule',
    'duplicate': 'duplicates do not inflate',
    'other_code': 'different error excluded',
    'other_ip': 'different IP not correlated',
    'repeat': 'second success must not reuse failures',
    'reset': 'previous success resets sequence',
}
checks = json.loads(Path(sys.argv[1]).read_text())['checks']
reference = {case['case']: case for case in checks}
with Path(__file__).with_name('adx-results.csv').open() as f:
    rows = list(csv.DictReader(f))
if (len(rows) != len(names) or {r['Scenario'] for r in rows} != set(names)
        or len(checks) != len(names) or set(reference) != set(names.values())):
    raise ValueError('Missing, unexpected or repeated scenario')
for row in rows:
    ref = reference[names[row['Scenario']]]
    if not (row['Passed'] == 'true' and int(row['Observed']) == int(row['Expected'])
            == ref['actual_alerts'] == ref['expected_alerts']):
        raise ValueError(row['Scenario'])
    print(row['Scenario'], 'matched', row['Observed'])
print('Matched scenarios', len(rows))
print('Total alerts', sum(int(r['Observed']) for r in rows))
