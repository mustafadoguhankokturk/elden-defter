import os
HERE=os.path.dirname(os.path.abspath(__file__))
FIX=os.path.join(HERE,'fixtures')+'/'
OUT=os.path.join(HERE,'out')+'/'
import time,urllib.request
from playwright.sync_api import sync_playwright
B0='http://localhost:8765/'
init="localStorage.setItem('eldenDefter.db','http://localhost:8790');localStorage.setItem('eldenDefter.v1.inst','1');"
AND='Mozilla/5.0 (Linux; Android 14) Chrome/131 Mobile'
IOS='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 Mobile/15E148 Safari/604.1'
def mk(b,ua=AND):
    ctx=b.new_context(viewport={'width':390,'height':844},user_agent=ua)
    pg=ctx.new_page();pg.errs=[];pg.on('pageerror',lambda e:pg.errs.append(str(e)))
    pg.goto(B0);pg.evaluate(init);return pg
def link(pg,pw):
    pg.goto('about:blank');pg.goto(B0+'#gir='+pw);pg.wait_for_timeout(2500)
with sync_playwright() as p:
    b=p.chromium.launch();pgs=[]
    M=mk(b);pgs.append(M);M.goto('about:blank');M.goto(B0+'#kur');M.wait_for_timeout(400);M.click('#kGo');M.wait_for_timeout(7000)
    pws=M.locator('.pwc code').all_inner_texts();print('people:',list(zip(M.locator('.pwc b').all_inner_texts(),pws)))
    M.screenshot(path=OUT+'w0.png')
    f1=pws[1]
    A=mk(b);link(A,f1);A2=mk(b);link(A2,f1);A3=mk(b);link(A3,f1);A4=mk(b);link(A4,f1);pgs+= [A,A2,A3,A4]
    print('3 devices in:',A.is_hidden('#gate'),A2.is_hidden('#gate'),A3.is_hidden('#gate'),'| 4th:',A4.is_hidden('#gate'),A4.inner_text('#gMsg')[:45])
    A.fill('#q','Ahmet ustaya 15 bin verdim');A.click('#save');A.wait_for_timeout(1200)
    print('A2 sees:','Ahmet Usta' in A2.inner_text('#view'))
    Bp=mk(b);link(Bp,pws[2]);pgs.append(Bp);print('friend2 in:',Bp.is_hidden('#gate'),'| sees friend1 data:','Ahmet Usta' in Bp.inner_text('#view'))
    print('nudge on A:',A.locator('[data-a=pwOwn]').count())
    print('KPI:',A.inner_text('#kOut'));A.screenshot(path=OUT+'w1.png')
    A.click('[data-a=pwOwn]');A.click('[data-a=pwOwn]');A.wait_for_timeout(2500);newpw=A.locator('.pwc code').inner_text();print('new pw:',newpw)
    A.screenshot(path=OUT+'w2.png',full_page=True)
    A2.evaluate("document.dispatchEvent(new Event('visibilitychange'))");A2.wait_for_timeout(1500);print('A2 kicked:',A2.is_visible('#gate'),'|',A2.inner_text('#gMsg'))
    A2.fill('#gPw',newpw);A2.click('#gGo');A2.wait_for_timeout(2500);print('A2 new pw in:',A2.is_hidden('#gate'),'| data:','Ahmet Usta' in A2.inner_text('#view'),'| nudge:',A2.locator('[data-a=pwOwn]').count())
    O=mk(b);link(O,f1);pgs.append(O);print('old pw (Mustafa):',O.inner_text('#gMsg'))
    I=mk(b,IOS);I.goto('about:blank');I.goto(B0+'#gir='+pws[3]);I.wait_for_timeout(800);pgs.append(I);print('iOS add-first shown:',I.is_visible('#ios'))
    I.screenshot(path=OUT+'w3.png')
    A.click('button[data-t=bugun]');A.click('#menuBtn');A.wait_for_timeout(100);A.click('[data-a=cihaz]');A.wait_for_timeout(1200);print('pw view:',A.inner_text('#view')[:160].replace('\n',' | '))
    for g in pgs:
        if g.errs:print('ERR',g.errs)
    b.close()
