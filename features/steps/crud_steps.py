from behave import given, when, then
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

@given('I have the JSONPlaceholder API endpoint')
def step_have_api_endpoint(context):
    context.base_url = BASE_URL
    context.response = None


@when('I create a post with title "{title}" and body "{body}"')
def step_create_post(context, title, body):
    url = f"{context.base_url}/posts"
    payload = {
        "title": title,
        "body": body,
        "userId": 1
    }
    context.response = requests.post(url, json=payload)


@when('I read the post with id {post_id:d}')
def step_read_post(context, post_id):
    url = f"{context.base_url}/posts/{post_id}"
    context.response = requests.get(url)


@when('I update the post with id {post_id:d} with title "{title}" and body "{body}"')
def step_update_post(context, post_id, title, body):
    url = f"{context.base_url}/posts/{post_id}"
    payload = {
        "id": post_id,
        "title": title,
        "body": body,
        "userId": 1
    }
    context.response = requests.put(url, json=payload)


@when('I delete the post with id {post_id:d}')
def step_delete_post(context, post_id):
    url = f"{context.base_url}/posts/{post_id}"
    context.response = requests.delete(url)


@then('the response status code should be {status_code:d}')
def step_response_status_code(context, status_code):
    assert context.response.status_code == status_code
