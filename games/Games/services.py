from games.adapters.datareader.repository import AbstractRepository
from games.domainmodel.model import Game, Review, User, make_review, Wishlist, make_wishlist
from datetime import datetime
import re

class NameNotUniqueException(Exception):
    pass


class UnknownUserException(Exception):
    pass


class AuthenticationException(Exception):
    pass


class NonExistentArticleException(Exception):
    pass
def get_game_by_id(repo: AbstractRepository, id):
    return repo.get_game_by_id(id)


def get_genres_by_game(game):
    return game.genres


def add_review(game_id: int, comment: str, rating: int, user_name: str, timestamp: datetime, repo: AbstractRepository):
    game = get_game_by_id(repo, game_id)
    user = repo.get_user(user_name)
    if user == None:
        raise UnknownUserException
    review = make_review(user, game, rating, comment, timestamp)
    repo.add_review(review)




def add_rating(repo: AbstractRepository, review: Review, new_rating: int):
    if isinstance(review, Review):
        review.rating = new_rating
        repo.add_review(review)
    else:
        raise ValueError("Review must be an instance of the Review class")




def add_favourite_game(repo: AbstractRepository, user_name: str,  game_id: int):
    game = get_game_by_id(repo, game_id)
    user = repo.get_user(user_name)
    if user == None:
        raise UnknownUserException
    #user.add_favourite_game(game)
    #make_wishlist(user,game)
    repo.add_game_wishlist(user_name, game)



def remove_favourite_game(repo: AbstractRepository, user_name: str, game_id: int):
    game = get_game_by_id(repo, game_id)
    user = repo.get_user(user_name)
    if user == None:
        raise UnknownUserException
    repo.remove_game_wishlist(user_name, game)


def get_average_rating(game):
    average_rating = 0
    for review in game.reviews:
        average_rating += review.rating

    average_rating = None if len(game.reviews) == 0 else average_rating // len(game.reviews)
    return average_rating


