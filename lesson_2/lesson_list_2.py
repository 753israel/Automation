from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()

page.goto("https://www.saucedemo.com/")
page.locator("#user-name").fill("standard_user")
page.locator("#password").fill("secret_sauce")
page.locator("#login-button").click()

lis_product = page.locator(".inventory_item_name") # מקבל רשימה של השמות
for item in range(lis_product.count()):
    text = lis_product.nth(item).inner_text().strip()
    if text in "Sauce Labs Bike Light":
        lis_product.nth(item).click()
        break
page.locator("#add-to-cart").click()
page.locator(".shopping_cart_link").click()
lis_soping_cart = page.locator(".inventory_item_name")
for i in range(lis_soping_cart.count()):
    text = lis_soping_cart.nth(i).inner_text().strip()
    if text in "Sauce Labs Bike Light":
        print("ok")
input()
