import os
from bisect import insort_left
from typing import List, Any
from datetime import date
from games.adapters.datareader.repository import AbstractRepository
from games.adapters.datareader.csvdatareader import GameFileCSVReader
from games.domainmodel.model import Game, Genre, Review, User, Wishlist, make_review, Publisher
from werkzeug.security import generate_password_hash
from pathlib import Path
import csv
from datetime import datetime


class MemoryRepository(AbstractRepository):

    def __init__(self):
        self.__unique_genres = list()
        self.__games = list()
        self.__users = list()
        self.__reviews = list()
        self.__wishlist = dict()
        self.__favorite_games = list()
        self.__publishers = list()

    def add_game(self, game: Game):
        if isinstance(game, Game):
            insort_left(self.__games, game)

    def get_games(self) -> List[Game]:
        return self.__games

    def get_number_of_games(self):
        return len(self.__games)

    def get_games_by_date(self, target_date: date) -> List[Game]:
        return [game for game in self.__games if game.release_date == target_date]

    def get_first_game(self) -> Any | None:
        if self.__games:
            return self.__games[0]
        return None

    def get_last_game(self) -> Any | None:
        if self.__games:
            return self.__games[-1]
        return None

    def get_games_by_id(self, id_list) -> List[Game]:
        return [game for game in self.__games if game.game_id in id_list]

    def get_game_ids_for_genre(self, genre_name: str) -> List[int]:
        genre_games = [game for game in self.__games if any(genre.genre_name == genre_name for genre in game.genres)]
        return [game.game_id for game in genre_games]

    def get_details_of_previous_game(self, game: Game) -> Any | None:
        index = self.__games.index(game)
        if index > 0:
            return self.__games[index - 1]
        return None

    def get_details_of_next_game(self, game: Game) -> Any | None:
        index = self.__games.index(game)
        if index < len(self.__games) - 1:
            return self.__games[index + 1]
        else:
            return None

    def get_games_by_publisher(self, publisher_name: str) -> List[Game]:
        return [game for game in self.__games if game.publisher.publisher_name == publisher_name]

    def get_games_by_genre(self, genre) -> List[Game]:
        genre_list = list()
        for game in self.__games:
            genres = [genre.genre_name for genre in game.genres]
            if genre in genres:
                genre_list.append(game)
        return genre_list

    def get_game_by_id(self, id) -> Game:
        return next((game for game in self.__games if game.game_id == id), None)

    def get_unique_genres(self):
        return self.__unique_genres

    def add_genre(self, genre: Genre):
        if isinstance(genre, Genre):
            insort_left(self.__unique_genres, genre)

    def get_number_of_games_by_genre(self, genre=None):
        if genre:
            return len(self.get_games_by_genre(genre))

        return self.get_number_of_games()

    def add_user(self, user: User):
        print()
        self.__users.append(user)

    def get_user(self, user_name) -> User:
        return next((user for user in self.__users if user.username == user_name), None)

    def add_review(self, review: Review):
        self.__reviews.append(review)

    def get_reviews(self):
        return self.__reviews

    def get_review(self, review) -> Review:
        pass


    def add_rating(self, review: Review, new_rating):
        review.rating = new_rating

    def add_game_wishlist(self, username: str, game: Game):
        if username in self.__wishlist:
            # Check if the game is already in the user's wishlist
            if game not in self.__wishlist[username]:
                self.__wishlist[username].append(game)
        else:
            self.__wishlist[username] = [game]

    def remove_game_wishlist(self, username: str, game: Game):
        if username in self.__wishlist and game in self.__wishlist[username]:
            self.__wishlist[username].remove(game)
        else:
            raise ValueError("Game not found in user's wishlist")

    def get_user_wishlist(self, username: str):
        if username in self.__wishlist:
            return self.__wishlist[username]
        else:
            return []

    def add_favorite_game(self, game: Game):
        self.__favorite_games.append(game)

    def remove_favorite_game(self, game: Game):
        if game in self.__favorite_games:
            self.__favorite_games.remove(game)
        else:
            raise ValueError("Game not found in repository")

    def get_favorite_games(self):
        return self.__favorite_games

    def add_publisher(self, publisher: Publisher):
        if isinstance(publisher, Publisher):
            insort_left(self.__publishers, publisher)

    def add_list_publisher(self, publisher: List[Publisher]):
        pass

    def add_list_games(self, games: List[Game]):
        pass

    def add_list_genre(self, genre: List[Genre]):
        pass

    # def add_multiple_publishers(self, publisher: List[Publisher]):
    #     self.__publisher_list.append((publisher))

    # def add_multiple_games(self, games: List[Game]):
    #     self.__games_list.append((games))
    #
    # def add_multiple_genres(self, genres: List[Genre]):
    #     self.__genre_list.append((genres))


def populate(repo: AbstractRepository):
    dir_name = os.path.dirname(os.path.abspath(__file__))
    games_file_name = os.path.join(dir_name, "games.csv")
    reader = GameFileCSVReader(games_file_name)

    reader.read_csv_file()
    games = reader.dataset_of_games
    genres = reader.dataset_of_genres

    for game in games:
        repo.add_game(game)

    for genre in genres:
        repo.add_genre(genre)
