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
    A.goto(B0);A.evaluate(init);A.goto('about:blank');A.goto(B0+'#gir='+pw);A.wait_for_timeout(2500)
    A.click('[data-a=pwOwn]');A.click('[data-a=pwOwn]');A.wait_for_timeout(2500);newpw=A.locator('.pwc code').inner_text()
    print('new card warn:',A.inner_text('.warn')[:80])
    A.click('#back');A.click('#menuBtn');A.wait_for_timeout(100);A.click('[data-a=cihaz]');A.wait_for_timeout(800)
    A.click('[data-a=pwShow]');A.wait_for_timeout(100)
    shown=A.locator('.hp code').inner_text();print('shown == new pw:',shown==newpw,'| old pw:',pw,'new:',newpw)
    A.screenshot(path=OUT+'pw1.png',full_page=True)
    A.reload();A.wait_for_timeout(1500);A.click('#menuBtn');A.wait_for_timeout(100);A.click('[data-a=cihaz]');A.wait_for_timeout(500);A.click('[data-a=pwShow]');print('after reload:',A.locator('.hp code').inner_text()==newpw)
    # old-format session without pw
    B=b.new_context(viewport={'width':390,'height':844},user_agent=UA).new_page();B.goto(B0);B.evaluate(init);B.goto('about:blank');B.goto(B0+'#gir='+newpw);B.wait_for_timeout(2500)
    B.evaluate("const s=JSON.parse(localStorage.getItem('eldenDefter.v1.oturum'));delete s.pw;localStorage.setItem('eldenDefter.v1.oturum',JSON.stringify(s))");B.reload();B.wait_for_timeout(1500)
    B.click('#menuBtn');B.wait_for_timeout(100);B.click('[data-a=cihaz]');B.wait_for_timeout(500);print('no-pw device:',B.locator('.hp p').first.inner_text())
    print('errs',errs);b.close()
