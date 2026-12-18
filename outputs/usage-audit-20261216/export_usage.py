"""Export recorded request usage and tool events; never estimate prices."""
import csv
import json
import re
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone, timedelta

OUT = Path(__file__).resolve().parent
ROOTS = {
    '01a27d72-00a5-7122-81e6-4aa2851a084a': 'TOPIK-I-manual-20261216',
    '01a27bf2-8a6d-7c11-b71f-a18c8cb518c6': 'TOPIK-II-0600-20261216',
}
EXAM = re.compile(r'PBT-T[12]-\d{4,}')

def iso_local(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(timezone(timedelta(hours=7))).isoformat()

def seconds(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00')).timestamp()

def role(name, root=False):
    if root: return 'main'
    for key, val in [('giai_mu', 'blind_solver'), ('giai-mu', 'blind_solver'), ('duyet_a', 'native_reviewer'), ('duyet-A', 'native_reviewer'), ('probe', 'model_probe'), ('soan', 'author'), ('sua_loi', 'revision'), ('dieu_phoi', 'coordinator_author')]:
        if key in name: return val
    return 'child_unknown'

def redact(value):
    value = re.sub(r'gAAAAA[A-Za-z0-9_=\-]+', '[ENCRYPTED]', value)
    value = re.sub(r'(?i)((?:password|passwd|access_token|api_key|MIWIZ_PASS)\s*[=:]\s*)[^\s,;]+', r'\1[REDACTED]', value)
    return value

def text_output(value):
    if isinstance(value, str): return value
    if isinstance(value, list):
        return '\n'.join(x.get('text', '') for x in value if isinstance(x, dict) and x.get('type') in ('text', 'input_text', 'output_text'))
    return json.dumps(value, ensure_ascii=False) if value is not None else ''

def commands(source):
    # JS cmd: string and JSON "cmd": string; do not export arbitrary file contents.
    found = []
    for m in re.finditer(r'(?:\bcmd|"cmd")\s*:\s*("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')', source):
        s = m.group(1)
        if s.startswith('"'):
            try: s = json.loads(s)
            except ValueError: s = s[1:-1]
        else: s = s[1:-1]
        found.append(redact(s))
    return '\n'.join(found)

def write_csv(name, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with (OUT / name).open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)

def main():
    metas = {}
    for p in Path('/Users/jessikaa/.codex/sessions/2026/12/16').glob('*.jsonl'):
        try: m = json.loads(p.open().readline())['payload']
        except (ValueError, KeyError): continue
        src = m.get('source', {})
        spawn = src.get('subagent', {}).get('thread_spawn', {}) if isinstance(src, dict) else {}
        metas[m['id']] = (p, m, spawn)
    selected = dict(ROOTS)
    while True:
        new = {i: selected[s.get('parent_thread_id')] for i, (_, m, s) in metas.items() if s.get('parent_thread_id') in selected and i not in selected}
        if not new: break
        selected.update(new)
    requests, tools, sessions = [], [], []
    for sid, group in sorted(selected.items()):
        p, meta, spawn = metas[sid]
        events = [json.loads(l) for l in p.open()]
        agent = spawn.get('agent_path') or spawn.get('agent_nickname') or sid
        # Legacy agents may have no path: recover role from the initial task text only.
        initial = '\n'.join(text_output(x.get('payload', {}).get('content', [])) for x in events if x.get('type') == 'response_item' and x.get('payload', {}).get('role') == 'user')[:30000]
        agent_role = role(agent, sid in ROOTS)
        if agent_role == 'child_unknown':
            for needle, val in [('giai-mu.md', 'blind_solver'), ('duyet-A.md', 'native_reviewer'), ('sua-loi.md', 'revision'), ('giao-viec/', 'author')]:
                if needle in initial: agent_role = val; break
        base = dict(root_session_id=next(r for r, label in ROOTS.items() if label == group), session_label=group, session_id=sid, parent_session_id=spawn.get('parent_thread_id', ''), agent_name=agent, agent_role=agent_role)
        current_model = ''; turn = ''; reqs = []; calls = []; outputs = {}; seen = set()
        for x in events:
            pay = x.get('payload', {}); kind = x.get('type'); ts = x.get('timestamp')
            if kind == 'turn_context': current_model = pay.get('model', current_model); turn = pay.get('turn_id', turn)
            if kind == 'token_usage_record':
                rid = pay.get('response_id') or sid + ':' + str(x.get('ordinal'))
                if rid in seen: continue
                seen.add(rid); u = pay.get('usage', {})
                inp = u.get('input_tokens', 0); read = u.get('cached_input_tokens', 0); write = u.get('cache_write_input_tokens', 0)
                reqs.append(dict(base, timestamp_utc=ts, timestamp_vietnam=iso_local(ts), request_id=rid, turn_id=pay.get('turn_id', turn), model=pay.get('model', current_model), input_total_tokens=inp, input_uncached_tokens=inp-read-write, cache_write_tokens=write, cache_read_tokens=read, output_tokens=u.get('output_tokens', 0), reasoning_output_tokens=u.get('reasoning_output_tokens', 0), total_tokens=u.get('total_tokens', 0), cost='', currency='', cost_status='not_recorded', source_file=str(p), source_ordinal=x.get('ordinal', '')))
            if kind == 'response_item' and pay.get('type') in ('function_call', 'custom_tool_call'):
                name = '.'.join(v for v in [pay.get('namespace'), pay.get('name')] if v)
                source = pay.get('arguments') or pay.get('input') or ''
                if not isinstance(source, str): source = json.dumps(source, ensure_ascii=False)
                cmd = commands(source)
                nested = sorted(set(re.findall(r'tools\.([\w]+)\s*\(', source)))
                runs = re.findall(r'scheduled_runner\.py\s+([\w-]+(?:\s+(?:gom|chuan-bi|gom-lai|giai-lai))?)', cmd)
                exams = sorted(set(EXAM.findall(source)))
                calls.append(dict(base, timestamp_utc=ts, timestamp_vietnam=iso_local(ts), turn_id=turn, call_id=pay.get('call_id', ''), tool_name=name, nested_tool_names='|'.join(nested), command=cmd, runner_subcommands='|'.join(runs), exam_codes='|'.join(exams), exam_attribution='explicit_tool_arguments' if exams else 'unknown', arguments_chars=len(source), source_file=str(p), source_ordinal=x.get('ordinal', '')))
            if kind == 'response_item' and pay.get('type') in ('function_call_output', 'custom_tool_call_output'):
                out = text_output(pay.get('output'))
                # Count original recorded output, but do not publish its contents.
                reported = re.findall(r'original_token_count["\\]*\s*:\s*(\d+)|original token count:\s*(\d+)', out)
                outputs[pay.get('call_id')] = dict(output_timestamp_utc=ts, output_chars=len(out), output_utf8_bytes=len(out.encode('utf-8')), output_reported_original_tokens='|'.join(a or b for a, b in reported), output_truncated=('truncated' in out.lower()), output_tokens_exact='')
        for c in calls:
            candidates = [r for r in reqs if r['turn_id'] == c['turn_id']] or reqs
            if candidates:
                near = min(candidates, key=lambda r: abs(seconds(r['timestamp_utc']) - seconds(c['timestamp_utc'])))
                c.update(request_id=near['request_id'], model=near['model'], request_link_method='nearest_usage_timestamp_same_turn', request_link_distance_seconds=round(abs(seconds(near['timestamp_utc']) - seconds(c['timestamp_utc'])), 3))
            c.update(outputs.get(c['call_id'], {}))
            tools.append(c)
        for r in reqs:
            linked = [c for c in calls if c.get('request_id') == r['request_id']]
            explicit = sorted({e for c in linked for e in c['exam_codes'].split('|') if e})
            path_exams = EXAM.findall(initial)
            # Agent names normalize hyphens to underscores.
            name_exam = re.search(r'pbt_t([12])_(\d{4})', agent, re.I)
            if not explicit and name_exam and agent_role not in ('main', 'coordinator_author'): explicit = ['PBT-T%s-%s' % name_exam.groups()]; attr = 'agent_name'
            elif explicit: attr = 'linked_tool_arguments'
            elif len(set(path_exams)) == 1: explicit = list(set(path_exams)); attr = 'initial_task'
            else: attr = 'unknown'
            r.update(exam_codes='|'.join(explicit), exam_attribution=attr, tool_names='|'.join(c['tool_name'] for c in linked), nested_tool_names='|'.join(sorted({t for c in linked for t in c['nested_tool_names'].split('|') if t})), runner_subcommands='|'.join(c['runner_subcommands'] for c in linked if c['runner_subcommands']), tool_output_chars=sum(c.get('output_chars', 0) for c in linked), tool_link_method='nearest_usage_timestamp_same_turn')
        requests.extend(reqs)
        sessions.append(dict(base, request_count=len(reqs), tool_count=len(calls), model_names='|'.join(sorted({r['model'] for r in reqs})), source_file=str(p)))
    requests.sort(key=lambda r: r['timestamp_utc']); tools.sort(key=lambda r: r['timestamp_utc'])
    write_csv('requests.csv', requests); write_csv('tools.csv', tools); write_csv('sessions.csv', sessions)
    with (OUT / 'requests.jsonl').open('w') as f:
        for r in requests: f.write(json.dumps(r, ensure_ascii=False)+'\n')
    summary = {}
    for label in ROOTS.values():
        rs = [r for r in requests if r['session_label'] == label]
        summary[label] = dict(requests=len(rs), sessions=sum(s['session_label']==label for s in sessions), tools=sum(t['session_label']==label for t in tools), totals={k:sum(r[k] for r in rs) for k in ['input_uncached_tokens','cache_write_tokens','cache_read_tokens','output_tokens','total_tokens']})
    (OUT/'summary.json').write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    assert all(r['input_uncached_tokens'] >= 0 for r in requests)
    assert len({(r['session_id'],r['request_id']) for r in requests}) == len(requests)

if __name__ == '__main__': main()
