"""Check the installed app keeps working when the site returns 404 or the server is gone.
Run from repo root: python3 tests/site_down_test.py"""
import os, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EMPTY = tempfile.mkdtemp()
import subprocess, sys, time
from playwright.sync_api import sync_playwright
def serve(d): return subprocess.Popen([sys.executable,'-m','http.server','8766'],cwd=d,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
s=serve(ROOT); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(); pg=ctx.new_page()
    pg.goto('http://localhost:8766/'); pg.wait_for_timeout(2500); pg.reload(); pg.wait_for_timeout(1000)
    print('sw', pg.evaluate('navigator.serviceWorker.getRegistration().then(r=>!!(r&&r.active))'))
    s.terminate(); s.wait(); s=serve(EMPTY); time.sleep(1.5)   # site "down": every page 404
    pg.goto('http://localhost:8766/'); pg.wait_for_timeout(1500)
    t=pg.inner_text('body'); print('site returns 404 -> app shown:', 'Birth Nakshatra' in t)
    s.terminate(); s.wait(); time.sleep(0.5)                        # server gone entirely
    pg.goto('http://localhost:8766/'); pg.wait_for_timeout(1500); ok2 = 'Birth Nakshatra' in pg.inner_text('body'); print('no server -> app shown:', ok2)
s.terminate()
