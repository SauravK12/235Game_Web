from games.adapters.datareader.repository import AbstractRepository
import re
from datetime import datetime

# from games.domainmodel.model import Game

def get_number_of_games(repo: AbstractRepository):
    return repo.get_number_of_games()


def get_games(repo: AbstractRepository, genre=None):
    games = repo.get_games_by_genre(genre) if genre else repo.get_games()
    game_list = []
    for game in games:
        game_info = {
            'game_id': game.game_id,
            'title': game.title,
            'price': game.price,
            'date': game.release_date,
            'image_url': game.image_url,
            'publisher': game.publisher,
            "description": game.description,
            'genre':game.genres,
            'pic1':game.pic1,
            'pic2':game.pic2
        }
        game_list.append(game_info)
    return game_list



def number_games_by_genre(repo: AbstractRepository, genre=None):
    return repo.get_number_of_games_by_genre(genre)


def search_games(repo: AbstractRepository, query: str, opt: str):
    all_games = get_games(repo)
    filtered = []

    # Perform the search based on the selected search
    if opt == 'title':
        filtered = [game for game in all_games if query.lower() in game['title'].lower()]
    elif opt == 'publisher':
        filtered = [game for game in all_games if query.lower() in game['publisher'].publisher_name.lower()]
    elif opt == 'game_id':
        filtered = [game for game in all_games if query.lower() in str(game['game_id']).lower()]

    return filtered


def get_unique_genre(repo: AbstractRepository):
    all_genres = repo.get_unique_genres()
    genre_list = [genre.genre_name for genre in all_genres]

    return genre_list


def get_filtered_games(repo: AbstractRepository, genre, order, query, search_option):
    if query and search_option:
        all_games = search_games(repo, query, search_option)
    else:
        all_games = get_games(repo, genre)

    return get_sorted_games(all_games, order)



def get_unique_genres(repo: AbstractRepository):
    genres = repo.get_unique_genres()
    genre_list = sorted([genre.genre_name for genre in genres])

    return genre_list

def get_page(repo: AbstractRepository, offset, num_of_games, genre, order, query, search_option):
    game_dict = get_filtered_games(repo, genre, order, query, search_option)
    start_index = offset * num_of_games
    end_index = start_index + num_of_games

    return game_dict[start_index:end_index]

def sort_key(game):
    cleaned_title = re.sub(r'[^a-zA-Z]', '', game['title'])  # Remove non-letter characters
    return cleaned_title.lower()

def sort_key_date(game):
    # Access the date from the dictionary using the 'date' key
    return datetime.strptime(game['date'], "%b %d, %Y")

def get_sorted_games(games, order):
    if order == "Price":
        sorted_games = sorted(games, key=lambda game: game['price'])
    elif order == "Release Date":
        sorted_games = sorted(games, key=sort_key_date)
    else:
        sorted_games = sorted(games, key=sort_key)

    return sorted_games






