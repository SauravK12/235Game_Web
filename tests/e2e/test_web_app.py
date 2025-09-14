import pytest


def test_register(client):
    response = client.get('/authentication/register')
    assert response.status_code == 200

    response = client.post(
        '/authentication/register',
        data={
            'user_name': 'bruce',
            'password': 'Brucewayne1'
        }
    )

    assert response.headers['Location'] == '/authentication/login'


@pytest.mark.parametrize(('user_name', 'password', 'message'), (
        ('', '', b'Your user name is required'),
        ('cj', '', b'Your user name is too short'),
        ('test', '', b'Your password is required'),
        ('test', 'test', b'Your password must be at least 8 characters, and contain an upper case letter,\
            a lower case letter and a digit')

))
def test_register_with_invalid_input(client, user_name, password, message):
    # Check that attempting to register with invalid combinations of user name and password generate appropriate error
    # messages.
    response = client.post(
        '/authentication/register',
        data={'user_name': user_name, 'password': password}
    )
    assert message in response.data


def test_login(client, auth):
    # Verify login page is accessible
    response = client.get('/authentication/login')
    assert response.status_code == 200

    response = auth.login()  # Login
    assert response.headers['Location'] == '/'

    with client.session_transaction() as session:
        assert session['username'] == 'bruce'  # Check session with correct user_name


def test_logout(client, auth):
    auth.login()  # Log the user in
    with client.session_transaction() as session:
        auth.logout()  # Log the user out
        assert 'user_id' not in session  # Confirm session is deleted
