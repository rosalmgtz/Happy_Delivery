Feature: User login

  Scenario: Successful login with Admin
    Given the user "admin.qa@happy.com" exists in the database
    When I enter the password "1j.m46j7EfJG-Xq4"
    Then the system should allow me access

  Scenario: Login fails with wrong password
    Given the user "admin.qa@happy.com" exists in the database
    When I enter the password "wrong-password"
    Then the system should deny access

  Scenario: Login fails with non-existent user
    Given the user "ghost@happy.com" does not exist in the database
    When I enter the password "123456"
    Then the system should deny access