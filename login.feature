Feature: Add/Remove Elements

    Background: 
        Given The user is on the Add/remove elements page
    
    Scenario: Add N elements and remove M
        When User adds 5 elements
        And User removes 2 elements
        Then User refreshes page



