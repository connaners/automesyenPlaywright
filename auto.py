from playwright.sync_api import sync_playwright, expect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://testapp.idejongkok.com/")
    print(page.title())
    page.locator('//*[@id="email"]').fill('akusopo@yopmail.com')
    page.locator('//*[@id="password"]').fill('Pass1234!')
    page.locator('//*[@id="root"]/div/div/div[1]/form/button').click()
    expect(page.get_by_text('Welcome, '), 'akusopo@yopmail.com').to_be_visible()
    
    text_welcome = page.get_by_text("Welcome,")
    expect(text_welcome).to_be_visible()
    
    locator_user = page.locator('//*[@id="root"]/div/header/div/div/div[2]/span')
    expect(locator_user).to_contain_text("yopmail.com")
    print(locator_user.inner_text())
    
    page.close()
