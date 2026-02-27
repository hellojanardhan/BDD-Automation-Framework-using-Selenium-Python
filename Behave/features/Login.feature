Feature: Orange Login
Scenario: Perform Login Operation
    Given  Launch browser and Navigate to Login
    When Enter Valid creds
    Then Verify title of the page
    And Close the browser

