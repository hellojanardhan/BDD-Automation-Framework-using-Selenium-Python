from behave import given , when , then
# from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By

@given('Launch browser and Navigate to Login')
def launch_browser_and_navigate_to_login_page(context):
    # Driver is initialized in environment.py before_scenario hook
    context.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    context.driver.maximize_window()
    context.driver.implicitly_wait(10)


@when(u'Enter Valid creds')
def enter_valid_credentials(context):
    username=context.driver.find_element(By.XPATH,"//input[@placeholder='Username']")
    password=context.driver.find_element(By.XPATH,"//input[@placeholder='Password']")
    username.send_keys("Admin")
    password.send_keys("admin123")
    login_button=context.driver.find_element(By.XPATH,"//button[normalize-space()='Login']")
    login_button.click()


@then(u'Verify title of the page')
def verify_title_of_the_page(context):
    page_title=context.driver.title
    assert page_title== "OrangeHRM"


@then(u'Close the browser')
def logout_and_close_browser(context):
    user_dropdown_button=context.driver.find_element(By.XPATH,"//p[@class='oxd-userdropdown-name']")
    user_dropdown_button.click()

    logout_button=context.driver.find_element(By.XPATH,"//a[normalize-space()='Logout']")
    logout_button.click()

    # Don't close here - let environment.py after_scenario handle cleanup

