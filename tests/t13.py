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
    A.fill('#q','20.11 İş Bankası kartından Ahmet ustaya 5 bin çektim');A.wait_for_timeout(80);print('card:',A.inner_text('#cMeta'));A.click('#save');A.wait_for_timeout(300)
    A.fill('#q','4.12 betoncuya kartla 5010 çektim');A.wait_for_timeout(80);A.click('#save');A.wait_for_timeout(300)
    A.click('button[data-t=rapor]');A.wait_for_timeout(100)
    A.set_input_files('#pdfIn',FIX+'isbankasi_maximum.pdf');A.wait_for_timeout(4000)
    print('summary:',A.locator('#view p.note').nth(1).inner_text(),'| kart:',A.input_value('#exKart'))
    A.screenshot(path=OUT+'e1.png',full_page=True)
    # fill kisi for Koçtaş line(index1) and şok(0); remove shell (index 4)
    A.fill('input[data-exi="0"][data-f="kisi"]','Market');A.fill('input[data-exi="1"][data-f="kisi"]','Koçtaş');A.fill('input[data-exi="1"][data-f="santiye"]','Kartal')
    A.click('button[data-exi="4"][data-op="cikar"]');A.wait_for_timeout(100)
    print('btn:',A.inner_text('[data-a=exSave]'))
    A.click('[data-a=exSave]');A.wait_for_timeout(800);print('toast:',A.inner_text('#tMsg'))
    A.click('button[data-t=kisi]');A.wait_for_timeout(100);print('people:',A.locator('.pr .t').all_inner_texts())
    # re-upload -> all var
    A.click('button[data-t=rapor]');A.set_input_files('#pdfIn',FIX+'isbankasi_maximum.pdf');A.wait_for_timeout(3000)
    print('re-upload:',A.locator('#view p.note').nth(1).inner_text())
    # garanti with password
    A.click('#back');A.set_input_files('#pdfIn',FIX+'garanti_bonus.pdf');A.wait_for_timeout(3000)
    print('pw screen:',A.locator('#exPwIn').count())
    A.fill('#exPwIn','000');A.click('[data-a=exPw]');A.wait_for_timeout(2500);print('wrong:',A.locator('text=Şifre yanlış').count())
    A.fill('#exPwIn','123456');A.click('[data-a=exPw]');A.wait_for_timeout(3000)
    print('garanti summary:',A.locator('#view p.note').nth(1).inner_text(),'| kart:',A.input_value('#exKart'))
    A.screenshot(path=OUT+'e2.png',full_page=True)
    print('errs',A.errs,M.errs)
    b.close()
