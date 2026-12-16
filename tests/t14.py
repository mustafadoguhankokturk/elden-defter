import os
HERE=os.path.dirname(os.path.abspath(__file__))
FIX=os.path.join(HERE,'fixtures')+'/'
OUT=os.path.join(HERE,'out')+'/'
from playwright.sync_api import sync_playwright
B0='http://localhost:8765/'
init="localStorage.setItem('eldenDefter.db','http://localhost:8790');localStorage.setItem('eldenDefter.v1.inst','1');"
def mk(b):
    ctx=b.new_context(viewport={'width':390,'height':844},user_agent='Mozilla/5.0 (Linux; Android 13; SAMSUNG SM-M515F) SamsungBrowser/25.0 Chrome/121.0 Mobile')
    pg=ctx.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)));pg.goto(B0);pg.evaluate(init);return pg
with sync_playwright() as p:
    b=p.chromium.launch()
    M=mk(b);M.goto('about:blank');M.goto(B0+'#kur');M.wait_for_timeout(300);M.fill('#kDev','Test');M.click('#kGo');M.wait_for_timeout(3000)
    pw=M.locator('.pwc code').inner_text()
    A=mk(b);A.goto('about:blank');A.goto(B0+'#gir='+pw);A.wait_for_timeout(2500);A.click('[data-a=pwLater]')
    for t in ['3.11 Mehmet beyden 40 bin havale aldım','5.11 demirciye 8.500 eft gönderdim']:
        A.fill('#q',t);A.wait_for_timeout(80);A.click('#save');A.wait_for_timeout(300)
    A.click('button[data-t=rapor]');A.set_input_files('#pdfIn',FIX+'isbankasi_hesap_dokumu.pdf');A.wait_for_timeout(4000)
    print('title:',A.inner_text('.ph'),'| summary:',A.locator('#view p.note').nth(1).inner_text())
    print('prefilled names:',[A.input_value(x) for x in ['input[data-exi="4"][data-f="kisi"]','input[data-exi="5"][data-f="kisi"]','input[data-exi="6"][data-f="kisi"]']])
    A.screenshot(path=OUT+'d1.png',full_page=True)
    A.click('[data-a=exSave]');A.wait_for_timeout(800);print('toast:',A.inner_text('#tMsg'))
    A.click('button[data-t=kisi]');A.wait_for_timeout(100);print('people:',A.locator('.pr .t').all_inner_texts())
    A.click('button[data-t=rapor]');A.set_input_files('#pdfIn',FIX+'garanti_hesap_dokumu.pdf');A.wait_for_timeout(3500)
    print('garanti:',A.locator('#view p.note').nth(1).inner_text(),'| bank:',A.input_value('#exKart'))
    A.screenshot(path=OUT+'d2.png',full_page=True)
    print('errs',A.errs)
    b.close()
