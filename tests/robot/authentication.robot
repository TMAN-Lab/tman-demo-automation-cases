*** Settings ***
Documentation     Demo authentication tests for TestFlow Lite import.

*** Test Cases ***
Valid User Can Log In
    [Tags]    smoke    auth
    Given Login Page Is Open
    When User Signs In With Valid Credentials
    Then Dashboard Should Be Visible

Invalid Password Shows Error
    [Tags]    regression    auth
    Given Login Page Is Open
    When User Signs In With Invalid Password
    Then Inline Error Should Say    Invalid email or password

Locked Account Is Blocked
    [Tags]    regression    auth
    Given Locked User Exists
    When User Attempts To Sign In
    Then Account Locked Message Should Be Visible

Password Reset Email Can Be Requested
    [Tags]    smoke    auth
    Given Login Page Is Open
    When User Requests Password Reset
    Then Reset Email Should Be Queued

Logout Clears Current Session
    [Tags]    smoke    auth
    Given Authenticated Session Exists
    When User Logs Out
    Then Login Page Should Be Visible
