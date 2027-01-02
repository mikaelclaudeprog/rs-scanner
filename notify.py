# Compares today's setups with signals.json (yesterday) and emails the NEW Tier A/B ones.
import json, os, smtplib
from email.message import EmailMessage
cur = json.load(open('signals_today.json'))
prev = json.load(open('signals.json')) if os.path.exists('signals.json') else None
pm = {x['t']: x for x in prev or []}
new = [x for x in cur if x['tier'] in ('A', 'B') and (x['t'] not in pm or pm[x['t']]['setup'] != x['setup'] or (pm[x['t']]['tier'] == 'B' and x['tier'] == 'A'))]
json.dump(cur, open('signals.json', 'w'))
new.sort(key=lambda x: (x['setup'].startswith('Short'), x['tier'], -x['conf'], -x['rk']))
repo = os.environ.get('GITHUB_REPOSITORY', '/').split('/')
site = f"https://{repo[0]}.github.io/{repo[1]}/" if len(repo) == 2 else ''
if not new:
    print('No new Tier A/B signals today.'); raise SystemExit
def line(x):
    return f"{'SHORT' if x['setup'].startswith('Short') else 'LONG '} {x['c']:<7} {x['n']} | {x['setup']} | Tier {x['tier']} conf {x['conf']}/5 | RS {x['rk']} | 3M vs idx {x['x3']:+.1f}% | entry {x['px']:.2f} stop {x['stop']:.2f} target {x['tgt']:.2f} R/R {x['rr']:.1f}"
text = f"{len(new)} new signal(s) vs Euro Stoxx 50\n\n" + "\n".join(line(x) for x in new) + f"\n\nScreening output, not advice. Earnings dates are not checked.\n{site}"
print(text)
u, p, to = (os.environ.get(k) for k in ('EMAIL_USER', 'EMAIL_PASS', 'EMAIL_TO'))
if not (u and p and to):
    print('Email secrets not set - skipping send.'); raise SystemExit
try:
    m = EmailMessage(); m['Subject'] = f"RS Scanner: {len(new)} new signal(s)"; m['From'] = u; m['To'] = to; m.set_content(text)
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as s:
        s.login(u, p); s.send_message(m)
    print('Email sent to', to)
except Exception as e:
    print('Email failed:', e)
