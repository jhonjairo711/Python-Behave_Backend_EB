Feature: CRUD Operations on JSONPlaceholder API

  Scenario: Create a new post
    Given I have the JSONPlaceholder API endpoint
    When I create a post with title "Test Post" and body "This is a test post"
    Then the response status code should be 201

  Scenario: Read an existing post
    Given I have the JSONPlaceholder API endpoint
    When I read the post with id 1
    Then the response status code should be 200

  Scenario: Update an existing post
    Given I have the JSONPlaceholder API endpoint
    When I update the post with id 1 with title "Updated Post" and body "Updated content"
    Then the response status code should be 200

  Scenario: Delete an existing post
    Given I have the JSONPlaceholder API endpoint
    When I delete the post with id 1
    Then the response status code should be 200
