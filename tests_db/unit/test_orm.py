import pytest
from datetime import datetime

from sqlalchemy.exc import IntegrityError

from games.domainmodel.model import User, Game, make_review, Wishlist, Review, Publisher,Genre


def insert_user(empty_session, values=None):
    new_name, new_password = "BruceWayne", "PasswordTest5678"
    if values is not None:
        new_name, new_password = values[0], values[1]
    empty_session.execute('INSERT INTO users (username, password) VALUES (:username, :password)',
                          {'username': new_name, 'password': new_password})
    row = empty_session.execute('SELECT user_id from users where username = :username',
                                {'username': new_name}).fetchone()
    return row[0]

def insert_users(empty_session, users=None):
    user_ids = []
    for user in users:
        empty_session.add(user)
        empty_session.flush()  # Commit the user to the database and get an auto-generated user_id
        user_ids.append(user.user_id)
    return user_ids

def insert_game(empty_session):
    game = make_game()
    empty_session.execute(
        '''
        INSERT INTO games (
          game_id, 
          title, 
          price, 
          release_date, 
          description
        ) VALUES (
          :game_id,
          :title,
          :price,
          :release_date,
          :description
        );
        ''',
        {
            'game_id': game.game_id,
            'title': game.title,
            'price': game.title,
            'release_date': game.release_date,
            'description': game.description
        }
    )
    row = empty_session.execute(
        'SELECT game_id FROM games'
    ).fetchone()
    return row[0]

def make_game():
    game = Game(
        812345, "Fifa16"
    )
    game.description = "Play football with your favourite team"
    game.release_date = "Sep 14, 2016"
    game.publisher = Publisher("EA-Sports")
    game.price = 100
    return game

def make_genre():
    return Genre("Adventure")

def make_review(user, game, rating, comment):
    review = Review(user, game, rating, comment, timestamp=datetime.now())
    user.add_review(review)
    game.add_review(review)
    return review

def insert_genres(empty_session):
    empty_session.execute(
        'INSERT INTO genres (genre_name) VALUES ("Action"), ("Adventure")'
    )
    rows = list(
        empty_session.execute('SELECT (genre_name) FROM genres')
    )
    keys = tuple(
        row[0] for row in rows
    )
    return keys

def insert_game_genre_assocations(empty_session, game_id, genre_keys):
    stmt = 'INSERT INTO game_genres (game_id, genre_name) VALUES (:game_id, :genre_name)'
    for genre_key in genre_keys:
        empty_session.execute(
            stmt, {
                'game_id': game_id,
                'genre_name': genre_key
            }
        )

def insert_reviewed_game(empty_session):
    game_id = insert_game(empty_session)
    user_id = insert_user(empty_session)
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    empty_session.execute(
        'INSERT INTO reviews (user_id, game_id, comment, rating, timestamp) VALUES (:user_id, :game_id, :comment, :rating, :timestamp)',
        {
            'user_id': user_id,
            'game_id': game_id,
            'comment': 'Good Game',
            'rating': 4,
            'timestamp': timestamp
        }
    )
    row = empty_session.execute(
        'SELECT review_id FROM reviews'
    ).fetchone()
    return row[0]

def test_load_of_users(empty_session):
    users = list()
    users.append(User("James", "validpwd123")),
    users.append(User("Anthony", "anotherpwd123"))
    insert_users(empty_session, users)

    expected_users = [
        User("James", "validpwd123"),
        User("Anthony", "anotherpwd123")
    ]
    assert empty_session.query(User).all() == expected_users

def test_save_users(empty_session):
    user = User("sav", "validpwd123")
    empty_session.add(user)
    empty_session.commit()

    rows = list(empty_session.execute('SELECT username, password FROM users'))
    assert rows == [("sav", "validpwd123")]

def test_save_users_with_same_username(empty_session):
    insert_user(empty_session, (
        "sav",
        "validpwd123"
    ))
    empty_session.commit()

    with pytest.raises(IntegrityError):
        empty_session.add(
            User(
                "sav",
                "validpwd123456"
            )
        )
        empty_session.commit()

def test_load_game(empty_session):
    game_id = insert_game(empty_session)
    expected_game = make_game()
    fetched_game = empty_session.query(Game).one()
    assert expected_game == fetched_game
    assert game_id == fetched_game.game_id

def test_load_game_with_genre(empty_session):
    game_id = insert_game(empty_session)
    genre_keys = insert_genres(empty_session)
    insert_game_genre_assocations(
        empty_session,
        game_id,
        genre_keys
    )
    game = empty_session.query(Game).get(game_id)
    genres = [empty_session.query(Genre).get(key) for key in genre_keys]
    assert game.genres == genres

def test_load_reviewed_game(empty_session):
    insert_reviewed_game(empty_session)
    rows = empty_session.query(Game).all()
    game = rows[0]
    for review in game.reviews:
        assert review.game == game

def test_save_review(empty_session):
    game_id = insert_game(empty_session)
    user_id = insert_user(empty_session, ("Bruce", "Password123"))
    rows = empty_session.query(Game).all()
    game = rows[0]
    user = empty_session.query(User).filter(User._User__username == "Bruce").one()
    review_text = "Bad Game"
    rating = 2
    review = make_review(user, game, rating, review_text)
    empty_session.add(review)
    empty_session.commit()

    rows = list(
        empty_session.execute(
            'SELECT user_id, game_id, comment FROM reviews'
        )
    )
    assert rows == [(user_id, game_id, review_text)]

def test_saving_game(empty_session):
    game = make_game()
    empty_session.add(game)
    empty_session.commit()
    rows = list(
        empty_session.execute(
            'SELECT title, price, release_date, description FROM games'
        )
    )
    assert rows == [(
        game.title,
        game.price,
        game.release_date,
        game.description
    )]

def test_save_game_genres(empty_session):
    game = make_game()
    genre = make_genre()
    game.add_genre(genre)
    empty_session.add(game)
    empty_session.commit()
    rows = list(
        empty_session.execute(
            "SELECT game_id FROM games"
        )
    )
    game_id = rows[0][0]

    rows = list(
        empty_session.execute(
            'SELECT genre_name FROM genres'
        )
    )
    genre_key = rows[0][0]
    assert rows[0][0] == "Adventure"

    rows = list(
        empty_session.execute(
            'SELECT game_id, genre_name FROM game_genres'
        )
    )
    game_foreign_key = rows[0][0]
    genre_foreign_key = rows[0][1]

    assert game_id == game_foreign_key
    assert genre_key == genre_foreign_key

def make_user():
    user = User("DharmPatel", "TestPassword123")
    return user

def test_save_reviewed(empty_session):
    game = make_game()
    user = make_user()

    review_text = "This game was Amazing!!"
    rating = 5
    review = make_review(user, game, rating, review_text)
    empty_session.add(game)
    empty_session.commit()
    rows = list(
        empty_session.execute(
            'SELECT game_id FROM games'
        )
    )
    game_id = rows[0][0]
    rows = list(
        empty_session.execute(
            'SELECT user_id FROM users'
        )
    )
    user_id = rows[0][0]
    rows = list(
        empty_session.execute(
            'SELECT user_id, game_id, comment FROM reviews'
        )
    )
    assert rows == [(
        user_id,
        game_id,
        review_text
    )]
