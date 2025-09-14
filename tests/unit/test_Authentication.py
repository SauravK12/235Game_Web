

import pytest

from flask import session


from games.Authentication import services
from games.domainmodel.model import User
from werkzeug.security import generate_password_hash, check_password_hash



def test_add_and_get_user(repo_mock):
  # Choose a unique username for the test
  unique_username = "test_user"
  password = "Brucewayne1"

  # Add the user with the unique username
  services.add_user(unique_username, password, repo_mock)

  # Perform assertions to verify that the user was added successfully
  added_user = repo_mock.get_user(unique_username)
  assert added_user is not None
  assert added_user.username == unique_username



def test_authenticate_user(repo_mock):
  services.add_user("xander12", "Password123", repo_mock)
  failed = False
  try:
    services.authenticate_user("xander12", "WrongPassword", repo_mock)
    failed = True
  except:
    pass
  assert not failed
  services.authenticate_user("xander12", "Password123",repo_mock)
