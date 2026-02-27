from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By

@given(u'Open browser and Navigate to Login page')
def open_browser_and_navigate_login_page(context):
    # Driver is initialized in environment.py before_scenario hook
    context.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    context.driver.maximize_window()
    context.driver.implicitly_wait(10)

@then(u'Enter username "{}" and password "{}"')
def login_with_valid_creds(context , user, pwd):
    username = context.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
    password = context.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
    username.send_keys(user)
    password.send_keys(pwd)
    login_button = context.driver.find_element(By.XPATH, "//button[normalize-space()='Login']")
    login_button.click()


@then(u'Verify title of the page after login')
def verify_title_of_the_page(context):
    import time
    # Wait for page to fully load and render all content
    time.sleep(3)
    page_title=context.driver.title
    assert page_title!= "OrangeHRM"


@then(u'Perform Logout and close the browser')
def logout_and_close_browser(context):
    user_dropdown_button=context.driver.find_element(By.XPATH,"//p[@class='oxd-userdropdown-name']")
    user_dropdown_button.click()

    logout_button=context.driver.find_element(By.XPATH,"//a[normalize-space()='Logout']")
    logout_button.click()

    # Don't close here - let environment.py after_scenario handle cleanup
