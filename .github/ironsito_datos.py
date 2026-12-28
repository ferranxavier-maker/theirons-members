# Saca los datos del club ejecutando la app real, para que el Ironsito físico pueda contestar (28/12/2026).
import sys, functools, threading, http.server
from playwright.sync_api import sync_playwright
raiz, salida = sys.argv[1], sys.argv[2]
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=raiz)
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=s.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    g = b.new_page(timezone_id='Europe/Madrid', locale='es-ES')
    g.on('pageerror', lambda e: print('PE', str(e)[:200]))
    base = f'http://127.0.0.1:{s.server_port}'
    g.route('**/*', lambda r: r.continue_() if r.request.url.startswith((base,'data:','blob:')) else r.abort())
    g.goto(base + '/equipo.html?nocontar', wait_until='domcontentloaded'); g.wait_for_timeout(4000)
    t = g.evaluate("async () => _ironDatos() + '\\n\\n' + await _ironGolf()")
    b.close()
assert len(t) > 20000 and t.startswith('HOY: ') and 'EXECUTIVE' in t.upper(), 'datos incompletos'
open(salida, 'w', encoding='utf-8').write(t); print(len(t), 'letras')
