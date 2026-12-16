import os
from playwright.sync_api import sync_playwright
import http.server as h,threading,shutil,sys
with h.ThreadingHTTPServer(('127.0.0.1',0),h.SimpleHTTPRequestHandler) as server,sync_playwright() as p:
 threading.Thread(target=server.serve_forever,daemon=True).start()
 browser=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 tab=browser.new_page();tab.on('pageerror',lambda err:print(err));tab.goto('http://127.0.0.1:%d/monitor.html?%s'%(server.server_port,sys.argv[1]))
 tab.wait_for_function('window.ready');print(tab.evaluate('window.ready'));tab.locator('canvas').screenshot(path=sys.argv[1]+'/Monitor.png');browser.close();server.shutdown()
