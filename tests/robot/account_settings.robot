*** Settings ***
Documentation     Demo account settings tests for TestFlow Lite import.

*** Test Cases ***
Profile Display Name Can Be Updated
    [Tags]    account    smoke
    Given Account Settings Page Is Open
    When User Updates Display Name
    Then Updated Display Name Should Be Saved

Email Change Requires Verification
    [Tags]    account    regression
    Given Account Settings Page Is Open
    When User Changes Email Address
    Then Verification Banner Should Be Visible

Notification Preferences Persist
    [Tags]    account    regression
    Given Notification Settings Are Open
    When User Disables SMS Notifications
    Then SMS Notifications Should Remain Disabled After Reload

Two Factor Setup Shows Recovery Codes
    [Tags]    account    security
    Given Security Settings Are Open
    When User Enables Two Factor Authentication
    Then Recovery Codes Should Be Displayed

Api Token Creation Masks Secret
    [Tags]    account    security
    Given API Tokens Page Is Open
    When User Creates A Token Named    ci-demo
    Then Token Value Should Be Masked After Creation
