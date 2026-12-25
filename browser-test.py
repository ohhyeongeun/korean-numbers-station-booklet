"""Optional Chromium regression test: python browser-test.py (playwright and chromium)."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import tempfile

with tempfile.TemporaryDirectory() as scratch, sync_playwright() as p:
    browser = p.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_BIN'),args=['--no-sandbox'])
    url = Path('index.html').resolve().as_uri()
    page = browser.new_page(viewport={'width':360,'height':800}, accept_downloads=True)
    errors, network = [], []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.on('request', lambda req: network.append(req.url) if req.url.startswith(('https:','http:')) else None)
    page.goto(url)
    expect(page.locator('#fGrid .cell')).to_have_count(10)
    page.locator('#fSimBtn').click()
    expect(page.locator('#onAirText')).to_contain_text('ON AIR')
    page.locator('[data-mode=utility]').click()
    expect(page.locator('#onAirText')).not_to_contain_text('ON AIR')
    expect(page.locator('#uHashVal')).to_have_text(__import__('re').compile('^[a-f0-9]{64}$'))
    page.locator('[data-upreset=sample]').click()
    page.locator('#uMax').fill('4294967296')
    page.locator('#uGenBtn').click()
    expect(page.locator('#uHashVal')).to_have_text(__import__('re').compile('^[a-f0-9]{64}$'))
    page.locator('#uMax').fill('4294967297')
    page.locator('#uGenBtn').click()
    expect(page.locator('#uOutput')).to_contain_text('최대 범위')
    expect(page.locator('#uDlJson')).to_be_disabled()
    page.locator('[data-mode=vault]').click()
    note = '합성 데이터 🧪'
    phrase = '테스트용 길고 고유한 암호문구 · 복사 금지 예제'
    page.locator('#vText').fill(note)
    page.locator('#vPass').fill(phrase)
    page.locator('#vConfirm').fill(phrase)
    page.locator('#vRun').click()
    expect(page.locator('#vSave')).to_be_visible()
    with page.expect_download() as captured:
        page.locator('#vSave').click()
    box = Path(scratch,'message.bns')
    captured.value.save_as(box)
    assert note.encode() not in box.read_bytes()
    page.locator('#vMode').select_option('open')
    page.locator('#vFile').set_input_files(box)
    page.locator('#vPass').fill(phrase+' wrong')
    page.locator('#vRun').click()
    expect(page.locator('#vStatus')).to_contain_text('손상')
    expect(page.locator('#vSave')).not_to_be_visible()
    page.locator('#vPass').fill(phrase)
    page.locator('#vRun').click()
    expect(page.locator('#vSave')).to_be_visible()
    with page.expect_download() as captured:
        page.locator('#vSave').click()
    assert Path(captured.value.path()).read_bytes() == note.encode()
    page.locator('[data-mode=history]').click()
    expect(page.locator('#wrap-history article')).to_have_count(2)
    expect(page.locator('#wrap-history a')).to_have_count(12)
    expect(page.locator('#wrap-history a[href^="https://www.youtube.com/watch?"]')).to_have_count(5)
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    page.locator('[data-mode=vault]').click()
    expect(page.locator('#vSave')).not_to_be_visible()
    page.locator('[data-mode=fun]').click()
    local = page.evaluate("speechSynthesis.getVoices().filter(v=>v.localService && /^ko/i.test(v.lang)).length")
    if not local:
        page.locator('#fSpeakBtn').click()
        expect(page.locator('#ttsStatus')).to_contain_text('찾지 못했습니다')
    page.locator('#sdrReveal').click()
    expect(page.locator('#sdrStatus')).to_contain_text('먼저 주파수')
    page.locator('#sdrNumber').fill('7420')
    page.locator('#sdrNumber').press('Tab')
    expect(page.locator('#sdrRead')).to_contain_text('동조 완료')
    page.locator('#sdrNoise').check()
    for kind in ['position','code','verse']:
        page.locator('#sdrKind').select_option(kind)
        page.locator('#sdrReveal').click()
        rows = [l.split()[1:] for l in page.locator('#sdrCaption').inner_text().splitlines()]
        assert rows[0][1][1] == rows[1][1][3] == '·'
        merged = [''.join(y if x=='·' else x for x,y in zip(a,b)) for a,b in zip(*rows)]
        book = page.locator('#sdrBook li').all_text_contents()
        if kind=='position':
            answer = [next(s.split(': ')[1] for s in book if s.startswith(f'p.{t[:3]} · {int(t[3:])}번:')) for t in merged]
        elif kind=='code':
            answer = [next(s.split(': ')[1] for s in book if s.startswith(t+':')) for t in merged]
        else:
            answer = [next(s.split(': ')[1].split()[int(t[4])-1] for s in book if s.startswith(f'{int(t[:2])}장 {int(t[2:4])}절:')) for t in merged]
        page.locator('#sdrAnswer').fill(' '.join(answer))
        page.locator('#sdrCheck').click()
        expect(page.locator('#sdrFeedback')).to_contain_text('정답입니다')
    assert not errors and not network,(errors,network)

    tts = browser.new_page()
    tts.add_init_script("""(() => {
      window.spoken = []; window.cancels = 0;
      Object.defineProperty(window,'speechSynthesis',{value:{
        getVoices:()=>[{lang:'ko-KR',localService:false},{lang:'ko-KR',localService:true}],
        addEventListener:()=>{}, cancel:()=>window.cancels++,
        speak:u=>{if(!u.voice.localService)throw Error('voice not local');window.spoken.push(u.text);setTimeout(()=>u.onend?.(),5);}
      }});
      window.SpeechSynthesisUtterance=class {constructor(text){this.text=text;}};
    })()""")
    tts.goto(url)
    tts.locator('#fSpeakBtn').click()
    expect(tts.locator('#ttsStatus')).to_contain_text('마쳤습니다')
    words=tts.evaluate('window.spoken')
    assert len(words)==23 and words[1:11]==words[12:22] and words[11]=='다시 읽겠습니다.'
    tts.locator('#fSpeakBtn').click()
    tts.locator('[data-mode=vault]').click()
    expect(tts.locator('#wrap-vault')).to_be_visible()
    n=tts.evaluate('window.spoken.length')
    assert tts.evaluate('window.cancels')>=2
    tts.wait_for_timeout(100)
    assert tts.evaluate('window.spoken.length')==n
    browser.close()
print('Chromium: offline file encryption/decryption, RNG bounds, 360px archive layout, no outbound requests, and TTS queue verified.')
print(f'Installed Korean voices in the test browser: {local}; voice scheduling also checked with a test double.')
