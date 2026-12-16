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
    A.fill('#q','3.11 Mehmet beyden 40 bin havale aldım');A.wait_for_timeout(80);A.click('#save');A.wait_for_timeout(300)
    A.click('button[data-t=rapor]')
    for f in ['akbank_hareket.xlsx','yapikredi_ekstre.xlsx','isbank_hareket.xls','eski.xls']:
        A.set_input_files('#pdfIn',FIX+f);A.wait_for_timeout(2500)
        notes=A.locator('#view p.note');ln=[A.locator('.el .h').nth(i).inner_text().replace('\n',' ') for i in range(A.locator('.el').count())]
        print(f.ljust(22),A.inner_text('.ph'),'|',(notes.nth(1).inner_text() if notes.count()>1 else A.inner_text('#view p.empty')),'|',A.input_value('#exKart') if A.locator('#exKart').count() else '')
        for x in ln:print('     ',x)
        A.click('#back');A.wait_for_timeout(200)
    A.set_input_files('#pdfIn',FIX+'akbank_hareket.csv');A.wait_for_timeout(1500);print('akbank csv:',A.locator('#view p.note').nth(1).inner_text())
    print('errs',errs);b.close()
