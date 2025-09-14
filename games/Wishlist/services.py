from games.adapters.datareader.repository import AbstractRepository
from games.domainmodel.model import Game,  User, Wishlist, make_wishlist

class UnknownUserException(Exception):
    pass


class AuthenticationException(Exception):
    pass


class NonExistentArticleException(Exception):
    pass


def get_game_by_id(repo: AbstractRepository, id):
    return repo.get_game_by_id(id)
def get_user_wishlist(repo: AbstractRepository,user_name: str):
    return repo.get_user_wishlist(user_name)


def remove_favourite_game(repo: AbstractRepository, user_name: str, game_id: int):
    game = get_game_by_id(repo, game_id)
    user = repo.get_user(user_name)
    if user == None:
        raise UnknownUserException
    repo.remove_game_wishlist(user_name, game)