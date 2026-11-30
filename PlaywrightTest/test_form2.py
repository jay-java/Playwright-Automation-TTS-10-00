from playwright.sync_api import sync_playwright
import time
import os
def test_registration_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
        )
        page = browser.new_page()
        # Open website
        page.goto(
            "https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php"
        )
        page.wait_for_load_state("domcontentloaded")
        # 1. Enter Name
        page.locator("#name").fill("Jay Prajapati")
        # 2. Enter Email
        page.locator("#email").fill("jay123@gmail.com")
        # 3. Select Gender
        page.locator("input[type='radio']").nth(0).check()
        # 4. Enter Mobile Number
        page.locator("#mobile").fill("9876543210")
        # 5. Select Date of Birth
        page.locator("#dob").fill("2000-05-15")
        # 6. Enter Subject
        page.locator("#subjects").fill("Python, Playwright")
        # 7. Select Hobbies
        page.locator("input[type='checkbox']").nth(0).check()
        page.locator("input[type='checkbox']").nth(1).check()
        # 8. Address
        page.get_by_placeholder("Currend Address").fill("Ahmedabad, Gujarat, India")
        # 9. Select State
        page.locator("#state").select_option(label="NCR")
        # 10. Select City
        page.locator("#city").select_option(label="Agra")
        page.get_by_role("button", name="Submit").click()
        time.sleep(3)
        print("Registration form automation completed!")
        # browser.close()


