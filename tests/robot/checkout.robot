*** Settings ***
Documentation     Demo checkout tests for TestFlow Lite import.

*** Test Cases ***
Product Can Be Added To Cart
    [Tags]    smoke    checkout
    Given Product Detail Page Is Open
    When User Adds Product To Cart
    Then Cart Badge Should Show    1

Cart Quantity Can Be Increased
    [Tags]    regression    checkout
    Given Cart Contains One Product
    When User Changes Quantity To    3
    Then Cart Line Quantity Should Be    3

Expired Coupon Shows Validation Error
    [Tags]    regression    checkout
    Given Cart Contains Eligible Product
    When User Applies Coupon    SPRING-OLD
    Then Coupon Error Should Be Visible

Payment Failure Preserves Cart
    [Tags]    checkout    payment
    Given Cart Contains Two Products
    When Payment Provider Declines The Charge
    Then Cart Should Still Contain Two Products

Successful Checkout Shows Confirmation
    [Tags]    smoke    checkout
    Given Cart Contains One Product
    When User Completes Checkout
    Then Confirmation Number Should Be Visible
