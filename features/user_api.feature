Feature: User API Tests

  Background:
    Given the API base URL is "https://api.example.com"

  Scenario: Create a user and fetch it
    When I send POST "/users" with body:
      """
      {
        "name": "John Doe",
        "email": "john@example.com"
      }
      """
    Then the response status code should be 201
    And the response JSON should contain "id"

    When I send GET "/users/{id}" using the saved id
    Then the response status code should be 200
    And the response JSON should have "name" equal to "John Doe"
