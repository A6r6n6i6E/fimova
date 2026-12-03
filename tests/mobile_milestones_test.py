#!/usr/bin/env python3
"""Touch, keyboard and per-scope milestones in isolated mobile Chromium.
Uses fake storage and a rendered stand-alone HTML. Does not emulate an Android IME.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import tempfile, os

ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/'fimova-demo.html').read_text(encoding='utf-8')
OUT=Path(os.environ.get('FIMOVA_TEST_OUT', tempfile.mkdtemp(prefix='fimova-v12-')))
OUT.mkdir(parents=True,exist_ok=True)


def mount(browser, size=(390,740)):
    context=browser.new_context(viewport={'width':size[0],'height':size[1]},is_mobile=True,has_touch=True,device_scale_factor=1)
    page=context.new_page()
    errors=[]
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.evaluate("""()=>{
      const entries={};window.__store=entries;
      Object.defineProperty(window,'localStorage',{configurable:true,value:{
        getItem:k=>entries[k]??null,setItem:(k,v)=>entries[k]=String(v),removeItem:k=>delete entries[k]
      }});
      Math.random=()=>.999;
    }""")
    page.set_content(HTML, wait_until='domcontentloaded')
    expect(page.locator('#prompt')).not_to_have_text('Wczytywanie…')
    return context,page,errors


def current(page):
    return page.evaluate("""()=>{
      const w=FIMOVA_DATA.words.find(w=>w.grade===Number(document.querySelector('#grade').value) &&
      (document.querySelector('#chapter').value==='*'||w.chapter===document.querySelector('#chapter').value) &&
      w.pl===document.querySelector('#prompt').textContent);
      return {id:w.id,pl:w.pl,en:w.en};
    }""")

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    ctx,page,errors=mount(browser)
    expect(page.locator('#reward-panel')).to_have_count(0)
    expect(page.locator('.milestone-marker')).to_have_count(4)
    expect(page.locator('#milestone-25')).not_to_have_class('earned')
    print('PASS: compact bar has four milestones; old reward panel is gone',flush=True)
    # First tap with on-screen keyboard-like constrained viewport. Native touch activation should still work.
    page.locator('#answer').fill('backpack')
    page.locator('#answer').focus()
    page.set_viewport_size({'width':390,'height':465})
    page.wait_for_timeout(350)
    assert page.evaluate('document.activeElement?.id') == 'answer'
    page.locator('#primary').tap(timeout=10000)
    expect(page.locator('#feedback-title')).to_have_text('Świetnie! Już umiesz.')
    expect(page.locator('#learned-count')).to_have_text('1 z 10')
    expect(page.locator('#primary-label')).to_have_text('Następne słówko')
    assert page.locator('#input-error').is_hidden()
    print('PASS: single TOUCH tap checks answer while input is focused (viewport 390x465)',flush=True)
    page.screenshot(path=str(OUT/'mobile-answered-short.png'))
    page.wait_for_timeout(340)
    page.locator('#primary').tap(timeout=10000)
    expect(page.locator('#primary-label')).to_have_text('Sprawdź')
    expect(page.locator('#learned-count')).to_have_text('1 z 10')
    print('PASS: subsequent touch proceeds to next card only once',flush=True)
    page.set_viewport_size({'width':390,'height':740})
    page.locator('#answer').fill('incorrect answer')
    page.locator('#answer').focus()
    page.locator('#primary').tap(timeout=10000)
    expect(page.locator('#feedback-title')).to_have_text('Zapamiętaj:')
    expect(page.locator('#learned-count')).to_have_text('1 z 10')
    assert page.locator('#milestone-25').get_attribute('class') == 'milestone-marker'
    print('PASS: incorrect answer checked on first tap and adds no progress',flush=True)
    ctx.close()

    ctx,page,errors=mount(browser)
    for i in range(10):
        page.locator('#answer').fill(current(page)['en'])
        page.locator('#primary').tap(timeout=10000)
        n=i+1
        expect(page.locator('#learned-count')).to_have_text(f'{n} z 10')
        states={k:page.locator(f'#milestone-{k}').evaluate('(el)=>el.classList.contains("earned")') for k in (25,50,75,100)}
        should={25:n>=3,50:n>=5,75:n>=8,100:n>=10}
        assert states==should, (n,states,should)
        if n in [3,5,8,10]:
            percentage={3:25,5:50,8:75,10:100}[n]
            expect(page.locator('#feedback-note')).to_contain_text(f'{percentage}%')
            expect(page.locator('#feedback-title')).to_contain_text({25:'Gwiazdka',50:'Medal',75:'Puchar',100:'Korona'}[percentage])
            page.screenshot(path=str(OUT/f'milestone-{percentage}.png'))
            print(f'PASS: after {n}/10 mastered, {percentage}% reward is granted and announced',flush=True)
        page.wait_for_timeout(300)
        page.locator('#primary').tap(timeout=10000)
    expect(page.locator('#finished')).to_be_visible()
    print('PASS: all milestones reached exactly once; current chapter completed',flush=True)
    page.select_option('#chapter',value='*')
    # 10 learned out of 50 overall -> no 25% marker in whole-class view.
    expect(page.locator('#learned-count')).to_have_text('10 z 50')
    assert not page.locator('#milestone-25').evaluate('(el)=>el.classList.contains("earned")')
    print('PASS: milestone percentage automatically follows selected scope',flush=True)
    page.select_option('#chapter',index=1)
    expect(page.locator('#learned-count')).to_have_text('10 z 10')
    assert page.locator('#milestone-100').evaluate('(el)=>el.classList.contains("earned")')
    print('PASS: learned chapter shows earned markers when revisited',flush=True)
    assert not errors,errors
    ctx.close()
    browser.close()
    print('TOTAL: 11 touch/milestone checks')
