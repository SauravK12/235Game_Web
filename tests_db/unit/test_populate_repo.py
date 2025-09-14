
from sqlalchemy import select, inspect

from games.adapters.datareader.orm import metadata

def test_database_populate_inspect_table_name(database_engine):

    inspector = inspect(database_engine)
    assert sorted(inspector.get_table_names()) == sorted([
        'games',
        'genres',
        'reviews',
        'publishers',
        'game_genres',
        'users',
        'wishlists',
        'game_wishlists'
    ])

def test_database_populate_select_all_genres(database_engine):
    inspector = inspect(database_engine)
    name_of_genres_table = 'genres'
    assert name_of_genres_table in inspector.get_table_names()

    with database_engine.connect() as connection:

        select_statement = select([
            metadata.tables[name_of_genres_table]
        ])
        result = connection.execute(select_statement)

        all_genre_names = []
        for row in result:
            all_genre_names.append(row['genre_name'])

        assert len(all_genre_names) == 24
        assert 'Action' in all_genre_names
        assert 'Adventure' in all_genre_names

def test_database_populate_select_all_games(database_engine):
    inspector = inspect(database_engine)
    name_of_games_table = 'games'
    assert name_of_games_table in inspector.get_table_names()

    with database_engine.connect() as connection:

        select_statement = select([
            metadata.tables[name_of_games_table]
        ])
        result = connection.execute(select_statement)
        all_games = []
        for row in result:
            all_games.append((row['game_id'], row['title']))
        assert len(all_games) == 877
        assert all_games[0] == (3010, "Xpand Rally")

