import time
from playwright.sync_api import sync_playwright
URL='http://localhost:4600/'
with sync_playwright() as p:
    b=p.chromium.launch()
    ctx=b.new_context(viewport={'width':1280,'height':800},record_video_dir='/tmp/rec',record_video_size={'width':1280,'height':800})
    pg=ctx.new_page(); t0=time.time()
    pg.goto(URL); pg.wait_for_timeout(3000)
    def scroll(y):
        pg.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); pg.wait_for_timeout(900)
    def play_all():
        pg.evaluate("window.__done=false;document.getElementById('all').click()")
        pg.wait_for_function("window.__done===true",timeout=120000,polling=200)
    scroll(232); pg.wait_for_timeout(500); play_all()
    pg.wait_for_timeout(800); scroll(0); pg.wait_for_timeout(600)
    pg.evaluate("document.querySelector('#mode button[data-m=barber]').click()"); pg.wait_for_timeout(3000)
    scroll(232); pg.wait_for_timeout(500); play_all()
    pg.wait_for_timeout(600); pg.evaluate("showEnd()"); pg.wait_for_timeout(6000)
    print('elapsed',round(time.time()-t0,1))
    ctx.close(); b.close()
