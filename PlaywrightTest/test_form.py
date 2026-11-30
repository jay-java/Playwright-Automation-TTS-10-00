from playwright.sync_api import Page,expect

def test_form(page:Page):
    page.goto("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
    # page.get_by_placeholder("First Name").fill("playwright")
    #id
    page.locator("#name").fill("user name")

    #class
    # page.locator(".form-control").fill("user name")

    # page.get_by_placeholder("name@example.com").fill("user@gmail.com")
    # page.locator('//*[@id="email"]').fill("user@gmail.com")
    #
    # page.locator("#gender").click()

    page.locator("input[type='radio']").nth(1).check()


    # page.get_by_placeholder("Enter Mobile Number").fill("96876542310")
    page.locator("#mobile").fill("987654321")
    page.wait_for_timeout(3000)
    date = page.locator("input[type='date']")
    print("date : ",date)
    # date.fill("05-05-2020")
    mydate = "12"
    mymonth = "05"
    myyear = "2020"
    page.get_by_placeholder("Enter Subject").fill("Maths")
    page.locator("input[type='checkbox']").nth(0).check()
    page.locator("input[type='checkbox']").nth(1).check()

    page.get_by_placeholder("Currend Address").fill("Ahmedabad")
    page.pause()