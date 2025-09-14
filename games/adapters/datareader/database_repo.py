from datetime import date
from typing import List

from sqlalchemy import desc, asc
from sqlalchemy.orm.exc import NoResultFound


from sqlalchemy.orm import scoped_session

from games.domainmodel.model import User, Game, Publisher, Review, Wishlist, Genre
from games.adapters.datareader.repository import AbstractRepository


class SessionContextManager:
    def __init__(self, session_factory):
        self.__session_factory = session_factory
        self.__session = scoped_session(self.__session_factory)

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.rollback()

    @property
    def session(self):
        return self.__session

    def commit(self):
        self.__session.commit()

    def rollback(self):
        self.__session.rollback()

    def reset_session(self):
        # this method can be used e.g. to allow Flask to start a new session for each http request,
        # via the 'before_request' callback
        self.close_current_session()
        self.__session = scoped_session(self.__session_factory)

    def close_current_session(self):
        if not self.__session is None:
            self.__session.close()


class SqlAlchemyRepository(AbstractRepository):

    def __init__(self, session_factory):
        self._session_cm = SessionContextManager(session_factory)

    def close_session(self):
        self._session_cm.close_current_session()

    def reset_session(self):
        self._session_cm.reset_session()



    def add_game(self, game: Game):
        with self._session_cm as scm:
            scm.session.merge(game)
            scm.commit()

    def add_list_games(self, games: List[Game]):
        with self._session_cm as scm:
            for game in games:
                scm.session.merge(game)
            scm.commit()

    def get_game_by_id(self, game_id):
        game = None
        try:
            game = self._session_cm.session.query(Game).filter(Game._Game__game_id == game_id).one()
        except NoResultFound:
            pass

        return game

    def get_games(self) -> List[Game]:
        games = self._session_cm.session.query(Game).order_by(Game._Game__game_id).all()
        return games

    def get_number_of_games(self):
        total_games = self._session_cm.session.query(Game).count()
        return total_games

    def get_number_of_games_by_genre(self, genre=None):
        if genre:
            return len(self.get_games_by_genre(genre))

        return self.get_number_of_games()

    def get_games_by_genre(self, genre) -> List[Game]:
        games = self._session_cm.session.query(Game).filter(Game._Game__genres.any(_Genre__genre_name=genre)).all()
        return games


    def add_genre(self, genre: Genre):
        with self._session_cm as scm:
            scm.session.merge(genre)
            scm.commit()

    def add_list_genre(self, genres: List[Genre]):
        with self._session_cm as scm:
            for genre in genres:
                scm.session.merge(genre)
            scm.commit()

    def get_unique_genres(self):
        genres = self._session_cm.session.query(Genre).all()
        return genres

    def add_user(self, user: User):
        with self._session_cm as scm:
            scm.session.add(user)
            scm.commit()

    def get_user(self, username: str) -> User:
        user = None
        try:
            user = self._session_cm.session.query(User).filter(User._User__username == username).one()
        except NoResultFound:
            pass

        return user

    def get_users(self):
        return self._session_cm.session.query(User).all()


    def add_review(self, review: Review):
        with self._session_cm as scm:
            session = scm.session
            session.add(review)
            scm.commit()


    def get_reviews(self):
        with self._session_cm as scm:
            session = scm.session
            return session.query(Review).all()

    def add_rating(self, review: Review, new_rating: int):
        with self._session_cm as scm:
            if 0 <= new_rating <= 5:
                review.rating = new_rating
                scm.commit()
            else:
                raise ValueError("Rating must be an integer between 0 and 5")


    def add_game_wishlist(self, username: str, game: Game):
        user = None
        try:
            user = self._session_cm.session.query(User).filter(User._User__username == username).one()
        except NoResultFound:
            pass

        if user and user.user_id:
            with self._session_cm as scm:
                session = scm.session

                user_id = user.user_id
                wishlist_query = session.query(Wishlist).filter(Wishlist.user_id == user_id).first()

                if not wishlist_query:
                    wishlist_query = Wishlist(user)
                    session.add(wishlist_query)

                wishlist_query.add_game(game)

                scm.commit()

    def remove_game_wishlist(self, username: str, game: Game):
        user = None
        try:
            user = self._session_cm.session.query(User).filter(User._User__username == username).one()
        except NoResultFound:
            pass

        if user and user.user_id:
            with self._session_cm as scm:
                session = scm.session

                user_id = user.user_id
                wishlist_query = session.query(Wishlist).filter(Wishlist.user_id == user_id).first()

                if wishlist_query:
                    wishlist_query.remove_game(game)

                scm.commit()

    def get_user_wishlist(self, username: str):
        user = None
        try:
            user = self._session_cm.session.query(User).filter(User._User__username == username).one()
        except NoResultFound:
            pass

        game_list = []

        if user and user.user_id:
            with self._session_cm as scm:
                session = scm.session

                # Query the wishlist associated with the user
                user_id = user.user_id
                wishlist_query = session.query(Wishlist).filter(Wishlist.user_id == user_id).first()

                if wishlist_query:
                    game_list=wishlist_query.list_of_games()

        return game_list



    def add_publisher(self, publisher: Publisher):
        with self._session_cm as scm:
            scm.session.merge(publisher)
            scm.commit()

    def add_list_publisher(self, publishers: List[Publisher]):
        with self._session_cm as scm:
            for publisher in publishers:
                scm.session.merge(publisher)
            scm.commit()


