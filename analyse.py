"""Rebuild every table and count from the checked data. Run: python3 analyse.py"""
import csv, json, os
from collections import Counter
read = lambda p: list(csv.DictReader(open(p)))
Q = ['A1','A2','A3','A4','A5','A6','A7','A8','T1','T2','T3','R1','R2','L1','P1']
raw = {(r['venue'], r['question']): r['answer'] for b in 'ABCDEFG' for r in read(f'data/raw/{b}.csv')}
rows = [r for b in ('AB','CD','EF','G') for r in read(f'data/check/{b}.csv')]
types = {r['venue']: r['type'] for r in read('data/venues.csv')}
second = {(r['venue'], r['question']) for r in read('data/check/round2.csv')}
decide = {(r['venue'], r['question']): r for r in read('data/decisions.csv')}
assert len(rows) == len(raw) == 300 and set(types) == {v for v, _ in raw}
later = {('Uber Arena', 'A3'), ('Uber Eats Music Hall', 'A3')}  # read again on 25 December
checker = sum(r['old_answer'] != r['new_answer'] for r in rows); review = 0
for r in rows:
    k = r['venue'], r['question']; r['first'] = raw[k]; r['reread'] = r['how'] == 'retested' or k in second
    if k in decide:
        d = decide[k]; assert d['to'] != r['new_answer'], k
        review += 1; r['new_answer'], r['note'] = d['to'], d['note']; r['url'] = d['url'] or r['url']
A = {(r['venue'], r['question']): r['new_answer'] for r in rows}
drop = {(d['venue'], d['topic']) for d in read('data/dropped_conflicts.csv')}
conf = [c for b in ('AB','CD','EF','G') for c in read(f'data/check/conflicts_{b}.csv') if c['confirmed'] == 'yes' and (c['venue'], c['topic']) not in drop]
def write(p, head, body):
    with open(p, 'w', newline='') as f: w = csv.writer(f, quoting=csv.QUOTE_ALL); w.writerow(head); w.writerows(body)
write('data/answers.csv', ['venue','type','question','answer','first_answer','reread_by_second_agent','url','note','checked_on'],
      [[r['venue'], types[r['venue']], r['question'], r['new_answer'], r['first'], 'yes' if r['reread'] else 'no', r['url'], r['note'], '2026-12-25' if (r['venue'], r['question']) in later else '2026-12-24'] for r in rows])
write('data/conflicts.csv', ['venue','topic','url_1','says_1','url_2','says_2'], [[c[k] for k in ('venue','topic','url_1','says_1','url_2','says_2')] for c in conf])
os.makedirs('site', exist_ok=True)
json.dump([dict(v=r['venue'], q=r['question'], a=r['new_answer'], u=r['url'], n=r['note']) for r in rows], open('site/answers.json','w'), ensure_ascii=False, indent=0)
json.dump([dict(v=c['venue'], t=c['topic'], u1=c['url_1'], s1=c['says_1'], u2=c['url_2'], s2=c['says_2']) for c in conf], open('site/conflicts.json','w'), ensure_ascii=False, indent=0)
order = ['yes','partly','not_found','could_not_check']
if __name__ == '__main__':
    print('all', Counter(A.values()), '| conflicts', len(conf))
    print('changed by checker', checker, '| by review', review, '| final differs from first', sum(A[k] != raw[k] for k in A), '| reread', sum(r['reread'] for r in rows))
    print('direction', Counter((raw[k], A[k]) for k in A if A[k] != raw[k]))
    print('per question changed', Counter(k[1] for k in A if A[k] != raw[k]))
    for q in Q: c = Counter(A[v, q] for v in types); print(q, [c[o] for o in order], [v for v in types if A[v, q] == 'yes'])
    for v in types: c = Counter(A[v, q] for q in Q); print(v, types[v], [c[o] for o in order])
    for t in dict.fromkeys(types.values()):
        V = [v for v in types if types[v] == t]; c = Counter(A[v, q] for v in V for q in Q); n = sum(c.values()) - c['could_not_check']; print(t, len(V), f"{c['yes']}/{n}")
    print('A1&A3', [v for v in types if A[v,'A1'] == A[v,'A3'] == 'yes'], '| five basics', [v for v in types if all(A[v,q] == 'yes' for q in ('A1','A2','A3','A4','A8'))])
