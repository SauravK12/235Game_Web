import abc
from typing import List
from datetime import date

from games.domainmodel.model import Game, Review, Genre, User, Wishlist, Publisher

repo_instance = None


class RepositoryException(Exception):

    def __init__(self, message=None):
        print(f'RepositoryException: {message}')


class AbstractRepository(abc.ABC):

    @abc.abstractmethod
    def add_game(self, game: Game):
        """ adds game to a list of games in the repository.
        """
        raise NotImplementedError

    @abc.abstractmethod
    def get_games(self) -> list[Game]:
        """ Returns the Game  from the repository.

        If there is no Game with the given ID, this method returns None.
        """
        raise NotImplementedError

    @abc.abstractmethod
    def get_number_of_games(self):
        """ returns number of games from the repository.

        If there is no Game with the given ID, this method returns None.
        """
        raise NotImplementedError


    def get_games_by_publisher(self, publisher_name: str) -> List[Game]:
        """ Returns a list of Games published by the given publisher. """
        raise NotImplementedError

    def get_game_by_id(self, id) -> Game:
        raise NotImplementedError

    def get_games_by_genre(self, genre) -> List[Game]:
        raise NotImplementedError

    def get_number_of_games_by_genre(self, genre):
        """ Returns the number of games in the repository."""
        raise NotImplementedError

    def get_unique_genres(self):
        """ Returns a list of unique genres. """
        raise NotImplementedError

    def add_genre(self, genre: Genre):
        raise NotImplementedError

    def get_user(self, user_name) -> User:
        raise NotImplementedError

    def add_user(self, user: User):
        raise NotImplementedError

    def add_review(self, review: Review):
        raise NotImplementedError

    def get_review(self, review) -> Review:
        raise NotImplementedError

    def add_rating(self, review: Review, new_rating):
        raise NotImplementedError

    def add_game_wishlist(self, username: str, game: Game):
        raise NotImplementedError

    def remove_game_wishlist(self, username: str, game: Game):
        raise NotImplementedError

    def get_user_wishlist(self, username: str):
        raise NotImplementedError

    def add_favorite_game(self, game: Game):
        raise NotImplementedError

    def remove_favorite_game(self, game: Game):
        raise NotImplementedError

    def get_favorite_games(self):
        raise NotImplementedError

    def add_publisher(self, publisher: Publisher):
        raise NotImplementedError

    def add_list_publisher(self, publisher: List[Publisher]):
        raise NotImplementedError
    def add_list_games(self, games: List[Game]):
        raise NotImplementedError
    def add_list_genre(self, genre: List[Genre]):
        raise NotImplementedError
