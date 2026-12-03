Feature: Recording Management
  As a user of the recorder
  I want one press of Start to begin a recording
  so that every recording can be identified by its own ID

  Scenario: Generate Recording ID when Start is pressed
    Given the application is running
    And no recording is currently active
    When the user presses Start once
    Then a new recording should be initiated
    And a unique Recording ID should be generated
    And the Recording ID should be associated with the recording

  Scenario: Pressing Start again while recording is active
    Given the application is running
    And a recording is already active
    When the user presses Start again
    Then the existing recording should continue
    And the Recording ID should remain unchanged
    And no additional recording should be created
