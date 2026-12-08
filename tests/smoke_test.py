"""Open the built page at phone width, check for script errors, horizontal scroll, Rahu Kaal and offline loading.
Run from repo root: pip install playwright && playwright install chromium ; python3 tests/smoke_test.py"""
import subprocess, sys, time, os
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=root, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1); fails = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True); pg = ctx.new_page()
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto('http://localhost:8765/', timeout=20000); pg.wait_for_timeout(2500)
        if errs: fails.append(f'script errors: {errs}')
        if pg.evaluate('document.documentElement.scrollWidth') > 390: fails.append('horizontal scroll')
        if 'Rahu Kaal' not in pg.inner_text('body'): fails.append('Rahu Kaal missing')
        if pg.evaluate('navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))') is not True: fails.append('service worker not active')
        ctx.set_offline(True)
        try: pg.reload(timeout=10000); pg.wait_for_timeout(1000)
        except Exception as e: fails.append(f'offline reload failed: {e}')
        if 'Birth Nakshatra' not in pg.inner_text('body'): fails.append('offline page empty')
finally:
    srv.terminate()
print('PASS' if not fails else 'FAIL: ' + '; '.join(fails)); sys.exit(1 if fails else 0)
