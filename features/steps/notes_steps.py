from behave import given, when, then
from features.support.api_client import NotesApiClient
from features.support.factory import NoteFactory

# Инициализируем наш клиент API
api_client = NotesApiClient()

# --- GIVEN шаги (Подготовка данных) ---

@given('I have a valid note payload')
def step_given_valid_payload(context):
    context.payload = NoteFactory.create_valid_note_payload()

@given('I have an invalid note payload')
def step_given_invalid_payload(context):
    context.payload = NoteFactory.create_invalid_note_payload()

@given('there is an existing note in the system')
def step_given_existing_note(context):
    # Создаем заметку прямо перед тестом, чтобы быть уверенными, что она есть
    payload = NoteFactory.create_valid_note_payload()
    response = api_client.create_note(payload)
    assert response.status_code in [200, 201], "Failed to setup existing note"
    # Сохраняем ID созданной заметки для следующих шагов
    context.note_id = response.json().get("id")

@given('I have a non-existent note ID "{note_id}"')
def step_given_invalid_id(context, note_id):
    context.note_id = note_id

@given('I have a valid note payload for update')
def step_given_valid_update_payload(context):
    context.update_payload = {"title": "Updated Title", "content": "Updated content"}

# --- WHEN шаги (Действия) ---

@when('I send a request to create the note')
def step_when_create_note(context):
    context.response = api_client.create_note(context.payload)

@when('I send a request to get all notes')
def step_when_get_all_notes(context):
    context.response = api_client.get_all_notes()

@when('I send a request to get the note by its ID')
def step_when_get_note_by_id(context):
    context.response = api_client.get_note_by_id(context.note_id)

@when('I send a request to update the note by its ID')
def step_when_update_note(context):
    context.response = api_client.update_note(context.note_id, context.update_payload)

@when('I send a request to delete the note by its ID')
def step_when_delete_note(context):
    context.response = api_client.delete_note(context.note_id)

# --- THEN шаги (Проверки/Ассерты) ---

@then('the response status code should be {status_code:d}')
def step_then_status_code(context, status_code):
    assert context.response.status_code == status_code, \
        f"Expected {status_code}, but got {context.response.status_code}. Response: {context.response.text}"

@then('the response should contain the note ID')
def step_then_contains_id(context):
    json_data = context.response.json()
    assert "id" in json_data, "ID field is missing in response"

@then('the response should be an empty list')
def step_then_empty_list(context):
    json_data = context.response.json()
    assert isinstance(json_data, list), "Response is not a list"
    assert len(json_data) == 0, "List is not empty"

@then('the response list should not be empty')
def step_then_not_empty_list(context):
    json_data = context.response.json()
    assert isinstance(json_data, list), "Response is not a list"
    assert len(json_data) > 0, "List is empty"