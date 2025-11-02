import json
from pytest_bdd import scenarios, given, when, then, parsers

scenarios('../../features/user_api.feature')

@when(parsers.parse('I send POST "{path}" with body:\n{body}'))
def send_post(path, body, session, base_url, context):
    response = session.post(base_url + path, json=json.loads(body))
    context['response'] = response
    context['json'] = response.json()

@when(parsers.parse('I send GET "{path}" using the saved id'))
def send_get(path, session, base_url, context):
    user_id = context['json']['id']
    response = session.get(base_url + path.format(id=user_id))
    context['response'] = response
    context['json'] = response.json()

@then(parsers.parse('the response status code should be {code:d}'))
def check_status(code, context):
    assert context['response'].status_code == code

@then(parsers.parse('the response JSON should contain "{key}"'))
def check_json_key(key, context):
    assert key in context['json']

@then(parsers.parse('the response JSON should have "{key}" equal to "{value}"'))
def check_json_key_value(key, value, context):
    assert str(context['json'][key]) == value
