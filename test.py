from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright
with sync_playwright() as p, TemporaryDirectory() as tmp:
    b=p.chromium.launch()
    page=b.new_page(viewport={'width':360,'height':800})
    page.on('pageerror',lambda e: print(e))
    page.set_default_timeout(2500)
    page.goto(Path('index.html').resolve().as_uri())
    page.select_option('#lang','EN')
    page.click('#edit')
    page.fill('#restaurant','</script> & Nar')
    page.fill('#phone','994000000000')
    page.fill('#url','https://example.org/menu')
    assert page.locator('#qr svg').count()==1
    page.click('form .on')
    page.reload()
    assert page.inner_text('h1')=='</script> & Nar'
    page.click('#edit')
    with page.expect_download() as dl: page.click('button:text("index.html")')
    dest=Path(tmp)/'menu.html'
    dl.value.save_as(dest)
    page.goto(dest.as_uri())
    assert page.is_hidden('#edit') and page.inner_text('h1')=='</script> & Nar'
    page.locator('article button').first.click()
    page.locator('article button').nth(1).click()
    assert page.inner_text('footer strong')=='9.00 ₼'
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    page.click('footer button')
    assert page.get_attribute('dialog a','href').startswith('https://wa.me/994000000000?text=')
    b.close()
