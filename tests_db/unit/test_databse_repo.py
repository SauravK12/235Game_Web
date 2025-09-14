from datetime import date, datetime

import pytest

import games.adapters.datareader.repository as repo
from games.adapters.datareader.database_repo import SqlAlchemyRepository
from games.domainmodel.model  import User, Game, make_review, Wishlist, Review,Publisher,Genre
from games.adapters.datareader.repository import RepositoryException

from datetime import date, datetime


def test_add_user(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    first_user = User(
        'brucewayne',
        'PasswordTest2419'
    )
    repo.add_user(first_user)
    second_user = User(
        'rpro',
        'PasswordTest123'
    )
    repo.add_user(second_user)
    get_first_user = repo.get_user('brucewayne')
    assert first_user is get_first_user and first_user == get_first_user

def test_not_retrieve_non_existant_user(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    assert repo.get_user('john') is None


def test_retrieve_total_games(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    assert repo.get_number_of_games() == 877

def test_add_game(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    game_count = repo.get_number_of_games()
    new_game = Game(4886, "Lego Batman")
    new_game.publisher = "Clark"
    new_game.description = "play as lego Batman"
    new_game.image_url = "google.com"
    new_game.release_date = 'Jan 11, 2011'
    new_game.price = 25
    repo.add_game(
        new_game
    )
    assert repo.get_number_of_games() == game_count + 1
    assert repo.get_game_by_id(4886) == new_game


def test_get_game(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    game = repo.get_game_by_id(1228870)
    assert game.title == "Bartlow's Dread Machine"
    assert game.genres == [
        Genre("Action")
    ]


def test_game_not_exist(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    game = repo.get_game_by_id(0000)
    assert game is None


def test_get_unique_genres(session_factory):
    repo = SqlAlchemyRepository(session_factory)
    genres = repo.get_unique_genres()
    assert len(genres) == 24
    assert Genre("RPG") in genres
    assert Genre("Adventure") in genres

