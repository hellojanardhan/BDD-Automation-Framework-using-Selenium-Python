Feature: Login functionality with parameter passing
Scenario:   Perform Login functionality
    Given Open browser and Navigate to Login page
    Then Enter username "Admin" and password "admin123"
    Then Verify title of the page after login
    And Perform Logout and close the browser
