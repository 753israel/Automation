from playwright.sync_api import sync_playwright, expect  # ייבוא Playwright ובדיקות expect

p = sync_playwright().start()  # הפעלת מנוע Playwright
browser = p.chromium.launch(headless=False, slow_mo=1000)  # דפדפן גלוי עם האטה לצפייה
page = browser.new_page()

page.goto("https://www.saucedemo.com/")

page.locator("#user-name").fill("standard_user")
page.locator("#password").fill("secret_sauce")
page.locator("#login-button").click()


lis = page.locator(".inventory_item_name")  # Locator שמייצג את כל שמות המוצרים
count = lis.count()                         # מספר האלמנטים שנמצאו

for item in range(count):
    titles1 = lis.nth(item).inner_text().strip()  # קורא את הטקסט של מוצר אחד בכל סיבוב
    if titles1 == "Sauce Labs Fleece Jacket":
        lis.nth(item).click()
        break


lis = page.locator(".inventory_item_name")
titles = lis.all_inner_texts()  # רשימת Python עם הטקסט של כל שמות המוצרים
print(titles)


