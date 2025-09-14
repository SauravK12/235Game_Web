from games.adapters.datareader.repository import AbstractRepository

def get_user_wishlist(repo: AbstractRepository,user_name: str):
    return repo.get_user_wishlist(user_name)

def get_user(repo: AbstractRepository, user_name: str):
    return repo.get_user(user_name)