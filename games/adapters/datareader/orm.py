from sqlalchemy import (
    Table, MetaData, Column, Integer, String, DateTime,
    ForeignKey, Text, Float
)
from sqlalchemy.orm import mapper, relationship, synonym, registry

from games.domainmodel.model import Game, Publisher, Genre, User, Review, Wishlist

metadata = MetaData()

mapper_registry = registry()

games_table = Table(
    'games', metadata,
    Column('game_id', Integer, primary_key=True, nullable=False),
    Column('title', Text, nullable=False),
    Column('price', Float, nullable=False),
    Column('release_date', String(50), nullable=False),
    Column('description', String(255), nullable=True),
    Column('image_url', String(255), nullable=True),
    Column('website_url', String(255), nullable=True),
    Column('pic1', String(255), nullable=True),
    Column('pic2', String(255), nullable=True),
    Column('publisher_name', ForeignKey('publishers.name'))
)

publishers_table = Table(
    'publishers', metadata,
    Column('name', String(255), primary_key=True)
)

genres_table = Table(
    'genres', metadata,
    Column('genre_name', String(64), primary_key=True, nullable=False)
)

game_genre_association = Table(
    'game_genres', metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('game_id', ForeignKey('games.game_id')),
    Column('genre_name', ForeignKey('genres.genre_name'))
)

users_table = Table(
    'users', metadata,
    Column('user_id', Integer, primary_key=True, autoincrement=True),
    Column('username', String(20), unique=True, nullable=False),
    Column('password', String(20), nullable=False)
)

reviews_table = Table(
    'reviews', metadata,
    Column('review_id', Integer, primary_key=True, autoincrement=True),
    Column('user_id', ForeignKey('users.user_id')),
    Column('game_id', ForeignKey('games.game_id')),
    Column('comment', String(255), nullable=False),
    Column('rating', Integer, nullable=False),
    Column('timestamp', DateTime, nullable=False)
)

wishlists_table = Table(
    'wishlists', metadata,
    Column('wishlist_id', Integer, primary_key=True, autoincrement=True),
    Column('user_id', ForeignKey('users.user_id'))

)

game_wishlists_association = Table(
    'game_wishlists', metadata,
    Column('id', Integer, primary_key=True, autoincrement=True),
    Column('game_id', ForeignKey('games.game_id')),
    Column('wishlist_id', ForeignKey('wishlists.wishlist_id'))
)


def map_model_to_tables():
    mapper_registry.map_imperatively(Publisher, publishers_table, properties={
        '_Publisher__publisher_name': publishers_table.c.name,
    })

    mapper_registry.map_imperatively(Game, games_table, properties={
        '_Game__game_id': games_table.c.game_id,
        '_Game__game_title': games_table.c.title,
        '_Game__price': games_table.c.price,
        '_Game__release_date': games_table.c.release_date,
        '_Game__description': games_table.c.description,
        '_Game__image_url': games_table.c.image_url,
        '_Game__website_url': games_table.c.website_url,
        '_Game__pic1': games_table.c.pic1,
        '_Game__pic2': games_table.c.pic2,
        '_Game__publisher': relationship(Publisher),
        '_Game__genres': relationship(Genre, secondary=game_genre_association),
        '_Game__reviews': relationship(Review, back_populates='_Review__game'),
    })

    mapper_registry.map_imperatively(Genre, genres_table, properties={
        '_Genre__genre_name': genres_table.c.genre_name,
    })

    mapper_registry.map_imperatively(User, users_table, properties={
        '_User__username': users_table.c.username,
        '_User__password': users_table.c.password,
        '_User__reviews': relationship(Review, back_populates='_Review__user'),

    })

    mapper_registry.map_imperatively(Review, reviews_table, properties={
        '_Review__rating': reviews_table.c.rating,
        '_Review__comment': reviews_table.c.comment,
        '_Review__timestamp': reviews_table.c.timestamp,
        '_Review__game': relationship(Game, back_populates='_Game__reviews'),
        '_Review__user': relationship(User, back_populates='_User__reviews'),
    })

    mapper_registry.map_imperatively(Wishlist, wishlists_table, properties={
        '_Wishlist__user': relationship(User),
        '_Wishlist__list_of_games': relationship(Game, secondary=game_wishlists_association)

    })
