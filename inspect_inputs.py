"""读取本地工程资料并检查交付文件之间的关联。"""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
FILES = ['rules/stations.watch', 'rules/review-draft.watch', 'routes.json', 'meters.json', 'handoff.ndjson']


def read(name):
    return json.loads((ROOT / name).read_text(encoding='utf-8'))


def lines(name):
    return [json.loads(line) for line in (ROOT / name).read_text(encoding='utf-8').splitlines() if line.strip()]


def inspect():
    stream = lines('handoff.ndjson')
    meters = read('meters.json')['drain']
    corrected = [r for r in stream if r.get('id') == 'wet-2']
    assert corrected[0]['at'] == corrected[1]['at'] < meters[0]['until']
    assert next(r['at'] for r in stream if r.get('id') == 'wet-3') == meters[1]['from']
    coverage = [r for r in stream if r.get('ref') == 'cal-95']
    assert coverage[0]['end'] > 2000 > coverage[1]['end']
    return f'{len(stream)} 项按到达顺序保存的观测资料'


if __name__ == '__main__':
    print(inspect())
