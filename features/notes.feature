Feature: API for managing notes
  As a user of the notes service
  I want to be able to create, read, update, and delete notes
  So that I can manage my information

    # --- ПОЛУЧЕНИЕ СПИСКА ЗАМЕТОК ---
  Scenario: Get list of notes when it's empty
    # Предполагаем, что база очищена перед этим тестом
    When I send a request to get all notes
    Then the response status code should be 200
    And the response should be an empty list

  # --- СОЗДАНИЕ ЗАМЕТОК ---
  Scenario: Successfully create a note (Valid data)
    Given I have a valid note payload
    When I send a request to create the note
    Then the response status code should be 200
    And the response should contain the note ID

  Scenario: Unsuccessfully create a note (Invalid data)
    Given I have an invalid note payload
    When I send a request to create the note
    Then the response status code should be 422

  Scenario: Get list of notes when notes exist
    Given there is an existing note in the system
    When I send a request to get all notes
    Then the response status code should be 200
    And the response list should not be empty

  # --- ПОЛУЧЕНИЕ ЗАМЕТКИ ПО ID ---
  Scenario: Get a note by valid ID
    Given there is an existing note in the system
    When I send a request to get the note by its ID
    Then the response status code should be 200

  Scenario: Get a note by invalid ID
    Given I have a non-existent note ID "999999"
    When I send a request to get the note by its ID
    Then the response status code should be 404

  # --- РЕДАКТИРОВАНИЕ ЗАМЕТКИ ПО ID ---
  Scenario: Update a note by valid ID
    Given there is an existing note in the system
    And I have a valid note payload for update
    When I send a request to update the note by its ID
    Then the response status code should be 200

  Scenario: Update a note by invalid ID
    Given I have a non-existent note ID "999999"
    And I have a valid note payload for update
    When I send a request to update the note by its ID
    Then the response status code should be 404

  # --- УДАЛЕНИЕ ЗАМЕТКИ ПО ID ---
  Scenario: Delete a note by valid ID
    Given there is an existing note in the system
    When I send a request to delete the note by its ID
    Then the response status code should be 200

  Scenario: Delete a note by invalid ID
    Given I have a non-existent note ID "999999"
    When I send a request to delete the note by its ID
    Then the response status code should be 404