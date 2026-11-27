# Adds the web-app tags to a freshly bundled index.html. Run after each rebuild: python3 add_pwa.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
if 'manifest.webmanifest' not in s:
    tags = ('<link rel="manifest" href="manifest.webmanifest">'
            '<meta name="theme-color" content="#1c1917">'
            '<meta name="mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-capable" content="yes">'
            '<meta name="apple-mobile-web-app-title" content="Nakshatra">'
            '<link rel="apple-touch-icon" href="apple-touch-icon.png">'
            '<link rel="icon" href="icon-192.png">'
            '<script>if("serviceWorker" in navigator){addEventListener("load",function(){navigator.serviceWorker.register("sw.js")})}</script>')
    import re
    m = re.search(r'<head[^>]*>', s, re.I)
    if m:
        s = s[:m.end()] + tags + s[m.end():]
    else:
        m = re.search(r'<html[^>]*>', s, re.I)
        s = s[:m.end()] + '<head>' + tags + '</head>' + s[m.end():]
    open(p, 'w', encoding='utf-8').write(s)
    print('added')
else:
    print('already present')
