import os
from typing import List
from pathlib import Path

from games.adapters.datareader.csvdatareader import GameFileCSVReader
from games.domainmodel.model import Genre, Game, Publisher
from games.adapters.datareader.repository import AbstractRepository


def populate(data_path: Path, repo: AbstractRepository):
    games_file_name = str(Path(data_path) / "games.csv")
    reader = GameFileCSVReader(games_file_name)

    reader.read_csv_file()

    publishers = reader.dataset_of_publishers
    games = reader.dataset_of_games
    genres = reader.dataset_of_genres

    repo.add_list_genre(genres)

    repo.add_list_games(games)

    repo.add_list_publisher(publishers)

    # Add publishers to the repo
    for publisher in publishers:
        repo.add_publisher(publisher)
    # Add games to the repo
    for game in games:
        repo.add_game(game)
    # Add genres to the repo
    for genre in genres:
        repo.add_genre(genre)


