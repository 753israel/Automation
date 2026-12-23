from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()

page.goto("https://galmatalon.github.io/tutorials/indexID.html")
page.locator("#firstname").fill("Israel")
page.locator("#lastname").fill("Buganim")
page.locator("#email").fill("Is@30455.com")

page.locator("#next").click()

page.locator("#Intermediate").click()
page.locator("#next").click()

page.locator("#streetname").clear()
page.locator("#streetname").fill("Naria")
page.locator("#city").fill("cvcc")
page.locator("#streetnumber").fill("13")
page.locator("#country").select_option(value="Italy") # מה שרואים בקוד
#page.locator("#country").select_option(index=0) לפי אינדקסים
#page.locator("#country").select_option(label="Argentina") מה שרואים בפועל בדף
page.locator("#finish").click()
mas = page.locator(".cta-title").inner_text()
print(mas)

