#1
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect



p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://the-internet.herokuapp.com/add_remove_elements/")
page.locator(".example button").click()
page.locator(".example > [onclick='addElement()']").click()
page.locator(".example > [onclick='addElement()']").click()
count = page.locator("#elements > [onclick='deleteElement()']").count()
print(count)
page.locator("#elements > [onclick='deleteElement()']").nth(0).click()
c = page.locator("#elements > [onclick='deleteElement()']").count()
print(c)

#2
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect



p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://www.mytinytodo.net/demo/#list/1")
total_befor = page.locator("#total").inner_text()
print(total_befor)
page.locator("#task").fill("Playwright Test 1")
page.locator("#newtask_submit").click()
page.locator("#task").fill("Playwright Test 2")
page.locator("#newtask_submit").click()
total = page.locator("#total").inner_text()
print(total)
input()

#3
from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect



p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()
page.goto("https://www.saucedemo.com/")
page.locator("#user-name").fill("standard_user")
page.locator("#password").fill("secret_sauce")
page.locator("#login-button").click()

lis = page.locator(".inventory_item_label > a")

count = lis.count()
for item in range(count):
    text = lis.nth(item).inner_text()
    if "Sauce Labs Backpack" in text:
        lis.nth(item).click()
        page.locator(".btn_inventory").click()
        page.go_back()
        break
for item in range(count):
    text1 = lis.nth(item).inner_text()
    if "Sauce Labs Bike Light" in text1:
        lis.nth(item).click()
        page.locator(".btn_inventory").click()
        page.go_back()
        page.locator(".shopping_cart_container > a").click()
        lis1 = page.locator(".inventory_item_name").all_inner_texts()
        break

print(lis1)