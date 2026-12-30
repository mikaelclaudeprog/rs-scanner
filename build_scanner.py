# Builds europe_rs_scanner_ready.html with prices embedded (no proxies needed).
# Usage: pip install yfinance pandas ; python build_scanner.py   (run next to europe_rs_scanner.html)
import re, json, sys, os, yfinance as yf
h = open('europe_rs_scanner.html', encoding='utf-8').read()
U = re.search(r"const U=`(.*?)`", h, re.S).group(1)
T = ['^STOXX50E'] + [s.split('|')[0] for s in U.split(';')]
d = yf.download(T, period='2y', interval='1d', group_by='ticker', auto_adjust=True, progress=False, threads=True)
out = {}
for t in T:
    try:
        x = d[t].dropna(subset=['Close', 'High', 'Low'])
        if len(x) > 50:
            out[t] = {i.strftime('%Y-%m-%d'): [round(float(r.Close), 3), round(float(r.High), 3), round(float(r.Low), 3), int(r.Volume) if r.Volume == r.Volume else 0] for i, r in x.iterrows()}
    except Exception as e:
        print('skip', t, e)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'europe_rs_scanner_ready.html'
os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(h.replace('/*EMB*/null', json.dumps(out), 1))
print(len(out), 'of', len(T), 'symbols embedded ->', OUT)
assert len(out) > 50, 'too few symbols downloaded'
