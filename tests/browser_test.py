#!/usr/bin/env python3
"""Grade 1-8 regression smoke test in isolated Chromium, no network/real storage."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from collections import Counter

p=Path(__file__).resolve().parents[1]
html=(p/'fimova-demo.html').read_text(encoding='utf-8')
errs=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':390,'height':740},is_mobile=True,has_touch=True)
    page.on('pageerror',lambda e: errs.append(str(e)))
    page.set_content(html,wait_until='load')
    page.wait_for_function("document.querySelectorAll('#grade option').length === 8")
    assert page.locator('#grade option').count()==8
    for grade in range(1,9):
        page.select_option('#grade',str(grade))
        info=page.evaluate(f"() => FIMOVA_DATA.words.filter(w=>w.grade==={grade}).length")
        count=info
        chapters=page.locator('#chapter option').count()-1
        assert chapters>=1
        page.select_option('#chapter','*')
        assert page.locator('#remaining-count').inner_text()==str(count),(grade,page.locator('#remaining-count').inner_text())
        assert page.locator('#prompt').inner_text().strip()
        for chapter in range(1,chapters+1):
            ch=page.locator('#chapter option').nth(chapter).get_attribute('value')
            page.select_option('#chapter',ch)
            assert page.locator('#chapter').input_value()==ch
            assert page.locator('#prompt').inner_text().strip()
        print(f'PASS class {grade}, {chapters} chapters, {count} words')
    # First-class learning path: a single tap checks and records an answer.
    page.select_option('#grade','1')
    page.select_option('#chapter','*')
    w=page.evaluate("""() => {
      const p=document.querySelector('#prompt').textContent;
      return FIMOVA_DATA.words.find(w=>w.grade===1&&w.pl===p)
    }""")
    page.locator('#answer').fill(w['en'])
    page.locator('#primary').tap()
    assert page.locator('#feedback').is_visible()
    assert page.locator('#learned-count').inner_text().startswith('1 z 50')
    assert page.locator('#primary-label').inner_text()=='Następne słówko'
    print('PASS grade 1 spelling and single-touch check')
    assert not errs,errs
    browser.close()
print('PASS no JavaScript errors')
