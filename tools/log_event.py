"""Protokolleintrag ohne Merge-Konflikt: python3 tools/log_event.py ok|error "Text" ["Text 2" ...]
Holt zuerst den neuesten Stand (der Upload-Workflow schreibt auch in status.json), haengt an, committet nur status.json und pusht."""
import datetime, json, subprocess, sys
def git(*a, ok=False):
    r = subprocess.run(('git',) + a, capture_output=True, text=True)
    if r.returncode and not ok: sys.exit(f'git {a[0]}: {r.stderr.strip()}')
    return r.returncode == 0
if len(sys.argv) < 3 or sys.argv[1] not in ('ok', 'error', 'info', 'warn'): sys.exit(__doc__)
for _ in range(4):
    git('pull', '-q', '--rebase', '--autostash', 'origin', 'main')
    s = json.load(open('status.json')); t = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    s.setdefault('events', []).extend({'t': t, 'level': sys.argv[1], 'msg': m} for m in sys.argv[2:])
    json.dump(s, open('status.json', 'w'), indent=2, ensure_ascii=False)
    git('commit', '-qm', 'status: ' + sys.argv[2][:60], '--', 'status.json')
    if git('push', '-q', 'origin', 'HEAD:refs/heads/main', ok=True): print('protokolliert'); sys.exit(0)
    git('reset', '-q', '--soft', 'HEAD~1'); git('checkout', '-q', 'HEAD', '--', 'status.json')
sys.exit('Push viermal fehlgeschlagen')
