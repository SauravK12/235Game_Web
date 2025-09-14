import pytest

import games.adapters.datareader.memory_repository as memoryRepository
from games import create_app

from games.domainmodel.model import User


@pytest.fixture
def repo_mock():
    repo = memoryRepository.MemoryRepository()
    memoryRepository.populate(repo)
    repo.add_user(User("bruce", "Brucewayne1"))
    return repo


@pytest.fixture
def client():
    TEST_DATA_PATH = 'games/tests/data'
    my_app = create_app({
        'TESTING': True,  # Set to True during testing.
        'TEST_DATA_PATH': TEST_DATA_PATH,  # Path for loading test data into the repository.
        'WTF_CSRF_ENABLED': False  # test_client will not send a CSRF token, so disable validation.
    })

    return my_app.test_client()


class AuthenticationManager:
    def __init__(self, client):
        self.__client = client
        user_name = 'bruce'
        password = 'Brucewayne1'
        self.__client.post(
            'authentication/register',
            data={'user_name': user_name,'password': password}
        )

    def login(self, username='bruce', password='Brucewayne1'):
        return self.__client.post(
            'authentication/login',
            data={'user_name': username,'password': password}
        )

    def logout(self):
        return self.__client.get('/authentication/logout')


@pytest.fixture
def auth(client):
    return AuthenticationManager(client)
