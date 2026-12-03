#!/usr/bin/env python3
"""Visual guard for reward messages on smallest practical mobile viewports."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parents[1]
html=(root/'fimova-demo.html').read_text('utf8')
out=root/'tests/reports/compact-1.2';out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    for w,h in [(320,568),(360,640),(390,740)]:
        ctx=browser.new_context(viewport={'width':w,'height':h},is_mobile=True,has_touch=True)
        page=ctx.new_page()
        page.evaluate("""()=>{let m={};Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>m[k]||null,setItem:(k,v)=>m[k]=v}});Math.random=()=>.999;}""")
        page.set_content(html)
        for n in range(10):
            value=page.evaluate("""()=>{let pl=document.querySelector('#prompt').textContent;let grade=Number(document.querySelector('#grade').value);let ch=document.querySelector('#chapter').value;return FIMOVA_DATA.words.find(x=>x.grade===grade && x.chapter===ch && x.pl===pl).en;}""")
            page.locator('#answer').fill(value)
            page.locator('#primary').tap()
            if n+1 in [3,5,8,10]:
                b=page.locator('#primary').bounding_box()
                centerx=b['x']+b['width']/2
                centery=b['y']+b['height']/2
                geometry=page.evaluate('''([x,y])=>({w:innerWidth,h:innerHeight,x:document.documentElement.scrollWidth,bottom:document.querySelector('#primary').getBoundingClientRect().bottom,hit:document.querySelector('#primary').contains(document.elementFromPoint(x,y))})''',[centerx,centery])
                assert geometry['x']<=w+1 and geometry['bottom']<=h+1 and geometry['hit'],(w,h,n,geometry)
                page.screenshot(path=str(out/f'{w}x{h}-{n+1}.png'))
            page.wait_for_timeout(305)
            page.locator('#primary').tap()
        ctx.close()
        print('PASS: milestones + action button visible at',w,'x',h,flush=True)
    browser.close()
