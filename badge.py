import json
p='/root/.claude/projects/-home-claude/3da16c44-591b-58bd-95cd-b252fecdb75a.jsonl'
cmd=None
for line in open(p):
    if 'const RivalBadge = {' in line and '"tool_use"' in line:
        d=json.loads(line)
        for c in d.get('message',{}).get('content',[]):
            if isinstance(c,dict) and c.get('type')=='tool_use':
                k=c.get('input',{}).get('command','')
                if k.startswith('cd /home/claude/tumblebowl && python3 - <<') and 'module = r' in k and cmd is None: cmd=k
body=cmd.split("python3 - <<'EOF'\n",1)[1].rsplit("\nEOF",1)[0]
a='R(""".mu-badge { width:""",""".rival-badge'
assert body.count(a)==1
body=body.replace(a,'R("""\n.mu-badge { width: clamp(120px""","""\n.rival-badge',1)
b='@media (prefers-reduced-motion: reduce) { .rival-badge, .rival-badge * { animation: none !important; } }\n.mu-badge { width:""")'
assert body.count(b)==1
body=body.replace(b,'@media (prefers-reduced-motion: reduce) { .rival-badge, .rival-badge * { animation: none !important; } }\n.mu-badge { width: clamp(120px""")',1)
open('badge.py','w').write(body)
print('ok')