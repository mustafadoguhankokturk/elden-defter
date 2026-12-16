import os
HERE=os.path.dirname(os.path.abspath(__file__))
FIX=os.path.join(HERE,'fixtures')+'/'
OUT=os.path.join(HERE,'out')+'/'
from playwright.sync_api import sync_playwright
B0='http://localhost:8765/'
init="localStorage.setItem('eldenDefter.db','http://localhost:8790');localStorage.setItem('eldenDefter.v1.inst','1');"
def mk(b):
    ctx=b.new_context(viewport={'width':390,'height':844},user_agent='Mozilla/5.0 (X11; Linux x86_64) Chrome/131',accept_downloads=True)
    pg=ctx.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)));pg.goto(B0);pg.evaluate(init);return pg
def link(pg,pw): pg.goto('about:blank');pg.goto(B0+'#gir='+pw);pg.wait_for_timeout(2500)
def say(pg,t,wait=60):
    pg.fill('#q',t);pg.wait_for_timeout(wait)
with sync_playwright() as p:
    b=p.chromium.launch()
    M=mk(b);M.goto('about:blank');M.goto(B0+'#kur');M.wait_for_timeout(300);M.fill('#kDev','Test');M.click('#kGo');M.wait_for_timeout(3000)
    pw=M.locator('.pwc code').inner_text()
    A=mk(b);link(A,pw);A2=mk(b);link(A2,pw)
    A.click('[data-a=pwLater]')
    A.screenshot(path=OUT+'c0.png')
    say(A,'Betoncuya 200 bin çek verdim, vadesi 15 şubat');print('card:',A.inner_text('#cMeta'))
    A.click('#save');A.wait_for_timeout(300)
    say(A,'Ali beyden 45 bin çek aldım 5 gün vadeli');print('card2:',A.inner_text('#cMeta'));A.click('#save');A.wait_for_timeout(300)
    say(A,'Kasada 50 bin var');print('kasa card:',A.inner_text('#cAmt'),'|',A.inner_text('#cWho'));A.click('#save');A.wait_for_timeout(300)
    say(A,'Hasana 5 bin verdim');A.click('#save');A.wait_for_timeout(200)
    say(A,'Mehmet beyden 20 bin aldım');A.click('#save');A.wait_for_timeout(200)
    say(A,'Demirciye 10 bin havale gönderdim');A.click('#save');A.wait_for_timeout(300)
    print('kasa now:',A.inner_text('.kasa b'))
    say(A,'kasayı saydım 64 bin');print('diff:',A.inner_text('#cWho'));A.click('#save');A.wait_for_timeout(1200)
    print('soon cheques:',A.locator('.ck2').count())
    A.screenshot(path=OUT+'c1.png',full_page=True)
    A.click('button[data-cek]');A.wait_for_timeout(1200)
    print('after paid:',A.locator('.ck2').count())
    A2.evaluate("document.dispatchEvent(new Event('visibilitychange'))");A2.wait_for_timeout(1200)
    print('A2 kasa:',A2.inner_text('.kasa b') if A2.locator('.kasa').count() else None,'| A2 soon:',A2.locator('.ck2').count())
    A.click('button[data-t=rapor]');A.click('button[data-per=tum]');A.wait_for_timeout(200)
    print('rapor cheques:',A.locator('.ck2').count())
    with A.expect_download() as d: A.click('[data-a=xlsx]')
    d.value.save_as(OUT+'c.xlsx')
    A.screenshot(path=OUT+'c2.png',full_page=True)
    # placeholder rotates
    A.click('button[data-t=bugun]');ph1=A.get_attribute('#q','placeholder');A.wait_for_timeout(3700);print('placeholder rotates:',ph1!=A.get_attribute('#q','placeholder'))
    for g in (M,A,A2):
        if g.errs:print('ERR',g.errs)
    b.close()
import openpyxl;wb=openpyxl.load_workbook(OUT+'c.xlsx');print(wb.sheetnames)
for r in wb['Bekleyen çekler'].iter_rows(values_only=True):print(r)
print([r for r in wb['Özet'].iter_rows(values_only=True) if r and r[0]=='Kasada nakit'])
