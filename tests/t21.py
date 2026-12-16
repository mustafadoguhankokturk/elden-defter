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
    A.goto(B0);A.evaluate(init);A.goto('about:blank');A.goto(B0+'#gir='+pw);A.wait_for_timeout(2500);A.click('[data-a=pwLater]')
    for t in ["Ahmet ustaya 5 bin verdim","Ahmet ustaya 3 bin verdim","Betoncuya 20 bin verdim","Mehmet beyden 40 bin aldım"]:
        A.fill('#q',t);A.wait_for_timeout(60);A.click('#save');A.wait_for_timeout(250)
    print('mic visible:',A.is_visible('#mic'),'| chips:',A.locator('#chips2 button').all_inner_texts())
    A.screenshot(path=OUT+'u1.png')
    A.click('#chips2 button >> nth=0');A.wait_for_timeout(50);print('after chip q:',repr(A.input_value('#q')))
    A.type('#q','2 bin verdim');A.wait_for_timeout(80);print('card:',A.inner_text('#cAmt'),'|',A.inner_text('#cWho'))
    A.click('#save');A.wait_for_timeout(200);print('toast:',A.inner_text('#tMsg'),'| undo visible:',A.is_visible('#tAct'))
    n1=A.locator('.row').count();A.click('#tAct');A.wait_for_timeout(300);print('rows before/after undo:',n1,A.locator('.row').count(),'|',A.inner_text('#tMsg'))
    A.click('#menuBtn');A.wait_for_timeout(200);print('menu items:',A.locator('.mi b').all_inner_texts())
    A.screenshot(path=OUT+'u2.png',full_page=True)
    A.click('[data-a=cihaz]');A.wait_for_timeout(300);print('cihaz view:',A.inner_text('.ph'));A.click('#back');A.wait_for_timeout(100);print('back to:',A.inner_text('.ph'))
    A.click('button[data-t=rapor]');A.wait_for_timeout(100);A.screenshot(path=OUT+'u3.png',full_page=True)
    print('rapor has ekstre/yedek?:',A.locator('text=Banka ekstresi').count(),A.locator('text=Yedek al').count())
    print('errs',errs);b.close()
