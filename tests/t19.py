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
    for t in ["Ahmet Abi'ye 5 bin verdim Kartal şantiye","ahmt abiye 3 bin verdim kartl şantiye","Ahmet Ali'ye 2 bin verdim"]:
        A.fill('#q',t);A.wait_for_timeout(80);print(t.ljust(42),'->',A.inner_text('#cWho'),'|',A.inner_text('#cMeta'));A.click('#save');A.wait_for_timeout(300)
    A.click('button[data-t=kisi]');A.wait_for_timeout(100);print('people:',A.locator('.pr .t').all_inner_texts())
    print('errs',errs);b.close()
