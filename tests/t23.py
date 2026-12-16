import os
HERE=os.path.dirname(os.path.abspath(__file__))
FIX=os.path.join(HERE,'fixtures')+'/'
OUT=os.path.join(HERE,'out')+'/'
from playwright.sync_api import sync_playwright
B0='http://localhost:8765/'
init="localStorage.setItem('eldenDefter.db','http://localhost:8790');"
UAS={'samsung':'Mozilla/5.0 (Linux; Android 13; SM-M515F) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/25.0 Chrome/121.0 Mobile Safari/537.36',
'chrome':'Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36',
'wa_webview':'Mozilla/5.0 (Linux; Android 14; SM-A54; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/131.0 Mobile Safari/537.36',
'ios':'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1',
'ios_chrome':'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/131.0 Mobile/15E148 Safari/604.1'}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,ua in UAS.items():
        A=b.new_context(viewport={'width':390,'height':844},user_agent=ua).new_page();errs=[];A.on('pageerror',lambda e:errs.append(str(e)))
        A.goto(B0);A.evaluate(init);A.reload();A.wait_for_timeout(3000)
        print(k,'| banner:',A.is_visible('#inst'),'|',A.inner_text('#instMsg')[:110],'| errs',errs)
    A=b.new_context(viewport={'width':390,'height':844},user_agent=UAS['samsung']).new_page();errs=[];A.on('pageerror',lambda e:errs.append(str(e)))
    A.goto(B0);A.evaluate(init);A.reload();A.wait_for_timeout(3000);A.click('#instX');A.reload();A.wait_for_timeout(3000)
    print('after X reload banner:',A.is_visible('#inst'),errs)
    b.close()
