#1
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://www.w3schools.com/python/")
lis = page.locator("a").all_inner_texts()
lis_list = []
for li in lis:
    if "list" in li.lower():
        lis_list.append(li)
print(lis_list)

#2
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://www.python.org/")
lis = page.locator("a").all_inner_texts()
lis_docs = []
for li in lis:
    if "docs" in li.lower():
        lis_docs.append(li)
print(lis_docs)

#3
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://en.wikipedia.org/wiki/Python_(programming_language)")
links = page.locator("a").all_inner_texts()
link_history = []
for link in links:
    if "history" in link.lower():
        link_history.append(link)
print(link_history)


#4
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://www.saucedemo.com/")

page.locator("#user-name").fill("standard_user")
page.locator("#password").fill("secret_sauce")
page.locator("#login-button").click()
lis = page.locator(".inventory_item_price").all_inner_texts()
lis_price = []
for item in lis:
    lis_price.append(item)
print(lis_price)
