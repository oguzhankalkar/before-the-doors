"""Mechanical checks for a small static website.

Usage: python3 tests/site_check.py URL_OR_FILE [--shots DIR]
Needs: pip install playwright, and `npm pack axe-core` or AXE=/path/to/axe.min.js for the accessibility part.
Exit code 1 if anything failed.
"""
import os, sys, pathlib
from playwright.sync_api import sync_playwright

target = sys.argv[1]
if "://" not in target:
    target = pathlib.Path(target).resolve().as_uri()
shots = sys.argv[sys.argv.index("--shots") + 1] if "--shots" in sys.argv else None
axe = os.environ.get("AXE")
bad = []
VISIBLE = "e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'}"
STATE = "()=>document.documentElement.outerHTML.length+'|'+document.title+'|'+document.body.innerText"

def say(ok, text):
    print(("ok    " if ok else "FAIL  ") + text)
    if not ok:
        bad.append(text)

with sync_playwright() as p:
    browser = p.chromium.launch()
    for name, w, h in (("desktop", 1280, 800), ("phone", 360, 740)):
        ctx = browser.new_context(viewport={"width": w, "height": h})
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))

        def fresh():
            page.goto(target)
            page.wait_for_timeout(500)

        fresh()
        say(len(page.inner_text("body")) > 200, f"{name}: page has text")
        sw = page.evaluate("document.documentElement.scrollWidth")
        say(sw <= w, f"{name}: no sideways scrolling ({sw} of {w} px)")
        dead = page.evaluate("[...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.getAttribute('href').slice(1)).filter(i=>i&&!document.getElementById(i))")
        say(not dead, f"{name}: links inside the page work {dead or ''}")
        if shots:
            pathlib.Path(shots).mkdir(parents=True, exist_ok=True)
            page.screenshot(path=f"{shots}/{name}.png", full_page=True)
        if axe:
            page.add_script_tag(path=axe)
            v = page.evaluate("async()=>(await axe.run()).violations.map(v=>v.id+' ('+v.impact+', '+v.nodes.length+'): '+v.nodes[0].target)")
            say(not v, f"{name}: accessibility rules {v or ''}")

        # Press every visible button on a fresh page. Something must change, and the page must not end up empty.
        total = page.locator("button").count()
        for i in range(total):
            fresh()
            b = page.locator("button").nth(i)
            if not b.evaluate(VISIBLE) or b.is_disabled() or b.get_attribute("aria-pressed") == "true":
                continue
            label = (b.inner_text() or b.get_attribute("aria-label") or f"button {i}").strip()[:40]
            before = page.evaluate(STATE)
            url = page.url
            b.click()
            page.wait_for_timeout(400)
            if page.url != url:
                say(True, f"{name}: '{label}' leaves the page")
                continue
            say(page.evaluate(STATE) != before, f"{name}: '{label}' does something")
            say(len(page.evaluate("document.body?document.body.innerText:''")) > 200, f"{name}: page is still usable after '{label}'")

        # Quick exit, if there is one: it must really go somewhere else, and Back must not bring the page back.
        fresh()
        if page.locator("#exit").count():
            ctx.route("**wikipedia.org/**", lambda r: r.fulfill(body="<title>elsewhere</title>elsewhere", content_type="text/html"))
            page.click("#exit")
            page.wait_for_timeout(700)
            say("wikipedia.org" in page.url, f"{name}: quick exit goes to another site")
            page.go_back()
            page.wait_for_timeout(300)
            say(page.url != target, f"{name}: Back does not return after quick exit")
            fresh()
            for _ in range(3):
                page.keyboard.press("Shift")
            page.wait_for_timeout(700)
            say("wikipedia.org" in page.url, f"{name}: quick exit with Shift three times")
        # Jump straight to the end. Nothing that appears on scrolling may stay invisible.
        fresh()
        page.evaluate("scrollTo({top:document.body.scrollHeight,behavior:'instant'})")
        page.wait_for_timeout(4000)
        hidden = page.evaluate("""[...document.querySelectorAll('main *')].filter(e=>{const s=getComputedStyle(e);
            return e.innerText&&e.innerText.trim()&&e.offsetParent&&(s.opacity==='0'||/^matrix\\(0, 0, 0, 0/.test(s.transform))}).length""")
        say(hidden == 0, f"{name}: nothing stays hidden after fast scrolling ({hidden})")
        say(not errors, f"{name}: no script errors {errors or ''}")
        ctx.close()
    browser.close()

print(f"\n{len(bad)} failed" if bad else "\nAll checks passed")
sys.exit(bool(bad))
