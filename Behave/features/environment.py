from selenium import webdriver
import os
import time

def before_scenario(context, scenario):
    """Setup before each scenario - Initialize the browser driver"""
    print(f"Starting scenario: {scenario.name}")
    context.driver = webdriver.Firefox()


def after_scenario(context, scenario):
    """Teardown after each scenario - Capture screenshot on failure and close browser"""
    print(f"Finished scenario: {scenario.name}")
    if scenario.status == "failed":
        # Create screenshots directory if it doesn't exist
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        # Add delay to ensure page content is fully rendered
        time.sleep(2)

        # Capture screenshot on failure with cleaner filename
        screenshot_path = f"screenshots/{scenario.name.replace(' ', '_')}_failed.png"
        if hasattr(context, 'driver') and context.driver:
            try:
                context.driver.save_screenshot(screenshot_path)
                print(f"\nScreenshot saved: {screenshot_path}")
            except Exception as e:
                print(f"Failed to capture screenshot: {e}")

    # Always close the browser, even if test failed
    if hasattr(context, 'driver') and context.driver:
        try:
            context.driver.quit()
        except Exception as e:
            print(f"Error closing browser: {e}")

