import os
HERE=os.path.dirname(os.path.abspath(__file__))
FIX=os.path.join(HERE,'fixtures')+'/'
OUT=os.path.join(HERE,'out')+'/'
from playwright.sync_api import sync_playwright
B0='http://localhost:8765/'
init="localStorage.setItem('eldenDefter.db','http://localhost:8790');localStorage.setItem('eldenDefter.v1.inst','1');"
UA='Mozilla/5.0 (Linux; Android 13; SAMSUNG SM-M515F) SamsungBrowser/25.0 Chrome/121.0 Mobile'
with sync_playwright() as p:
    b=p.chromium.launch()
    M=b.new_context(user_agent=UA).new_page();M.goto(B0);M.evaluate(init);M.goto('about:blank');M.goto(B0+'#kur');M.wait_for_timeout(300);M.fill('#kDev','Test');M.click('#kGo');M.wait_for_timeout(3000)
    pw=M.locator('.pwc code').inner_text()
    A=b.new_context(viewport={'width':390,'height':844},user_agent=UA).new_page();errs=[];A.on('pageerror',lambda e:errs.append(str(e)))
    A.add_init_script("window.__mails=[];const d=Object.getOwnPropertyDescriptor(Location.prototype,'href');")
    A.goto(B0);A.evaluate(init);A.goto('about:blank');A.goto(B0+'#gir='+pw);A.wait_for_timeout(2500)
    print('ilk: mailbox?',A.locator('.mailb').count())
    A.click('[data-a=pwLater]');A.wait_for_timeout(100);print('after Sonra mailbox?',A.locator('.mailb').count())
    A.screenshot(path=OUT+'m1.png')
    A.click('[data-a=mailGo]');A.wait_for_timeout(100);print('empty email toast:',A.inner_text('#tMsg'))
    A.fill('#mailIn','ahmet@gmail.com')
    reqs=[];A.on('request',lambda r:reqs.append(r.url))
    A.click('[data-a=mailGo]');A.wait_for_timeout(800)
    print('ask shown:',A.locator('[data-a=mailOk]').count(),'| mailto req:',[u[:90] for u in reqs if u.startswith('mailto')])
    A.screenshot(path=OUT+'m2.png')
    A.click('[data-a=mailOk]');A.wait_for_timeout(200);print('after Gitti mailbox?',A.locator('.mailb').count(),A.inner_text('#tMsg'))
    A.reload();A.wait_for_timeout(2000);print('after reload mailbox?',A.locator('.mailb').count())
    A.click('#menuBtn');A.click('[data-a=cihaz]');A.wait_for_timeout(300);A.click('[data-a=pwShow]');A.wait_for_timeout(100)
    print('cihaz note:',A.locator('.hp .note').inner_text() if A.locator('.hp .note').count() else None)
    A.click('[data-a=pwChange]');A.click('[data-a=pwChange]');A.wait_for_timeout(2500)
    print('after change: mailbox in cihaz?',A.locator('.mailb').count(),'| prefilled:',A.input_value('#mailIn'))
    A.screenshot(path=OUT+'m3.png',full_page=True)
    A.click('button[data-t=bugun]');A.wait_for_timeout(100);print('bugun mailbox after change?',A.locator('.mailb').count())
    print('errs',errs);b.close()
