from playwright.sync_api import sync_playwright, expect
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://testapp.idejongkok.com/")
    print(page.title())

# email kosong dan password kosong
    locator_email = page.locator("//input[@id='email']")
    locator_password = page.locator("//input[@id='password']")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    
    validation_message = locator_email.evaluate("element => element.validationMessage")
    print("bubble warning => ", validation_message)
    time.sleep(2)
    
# email invalid dan password valid
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusopi@yopmail.xom")
    locator_password = page.locator("//input[@id='password']")
    locator_password.fill("Pass1234!")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email invalid dan PW valid => ", locator_invalidCreds.inner_text())
    time.sleep(2)
    
# email valid dan password invalid
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusopo@yopmail.xom")
    locator_password = page.locator("//input[@id='password']")
    locator_password.fill("Pass12341")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email valid dan PW invalid => ", locator_invalidCreds.inner_text())
    time.sleep(2)
# email invalid dan password invalid
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusop1@yopmail.xom")
    locator_password = page.locator("//input[@id='password']")
    locator_password.fill("Pass12341")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email invalid dan PW invalid => ", locator_invalidCreds.inner_text())
    time.sleep(2)
# email kosong dan password valid
    locator_email = page.locator("//input[@id='email']")
    locator_email.clear()
    page.locator("//input[@id='password']").fill("Pass1234!")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email kosong dan PW valid => ", locator_invalidCreds.inner_text())
    
    validation_message = locator_email.evaluate("element => element.validationMessage")
    print("bubble warning => ", validation_message)
    time.sleep(2)
# email valid dan password kosong
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusopo@yopmail.com")
    locator_password = page.locator("//input[@id='password']")
    locator_password.clear()
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email kosong dan PW valid => ", locator_invalidCreds.inner_text())
    
    validation_message = locator_password.evaluate("element => element.validationMessage")
    print("bubble warning => ", validation_message)
    time.sleep(2)

# invalid format email dan password valid
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusopoyopmail.com")
    locator_password = page.locator("//input[@id='password']")
    locator_password.fill("Pass1234!")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    
    locator_invalidCreds = page.locator("//p[contains(text(),'Invalid')]")
    expect(locator_invalidCreds).to_contain_text("Invalid")
    print("Email kosong dan PW valid => ", locator_invalidCreds.inner_text())
    
    validation_message = locator_email.evaluate("element => element.validationMessage")
    print("bubble warning => ", validation_message)
    time.sleep(2)
# email valid dan password valid
    locator_email = page.locator("//input[@id='email']")
    locator_email.fill("akusopo@yopmail.com")
    locator_password = page.locator("//input[@id='password']")
    locator_password.fill("Pass1234!")
    page.locator("//*[@id='root']/div/div/div[1]/form/button").click()
    
    locator_user = page.locator("//*[@id='root']/div/header/div/div/div[2]/span")
    expect(locator_user).to_contain_text("yopmail.com")
    print(locator_user.inner_text())
    time.sleep(2)
    
    page.close()
