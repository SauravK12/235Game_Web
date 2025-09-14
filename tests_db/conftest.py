import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, clear_mappers

from games.adapters.datareader import database_repo, repo_populate
from games.adapters.datareader.orm import metadata, map_model_to_tables

from utils import get_project_root

TEST_DATABASE_URI_FILE = "sqlite:///gamelab-test.db"
TEST_DATABASE_URI_IN_MEMORY = "sqlite://"
TEST_DATA_PATH_DATABASE_FULL = get_project_root() / "games" / "adapters" / "datareader"
TEST_DATA_PATH_DATABASE_LIMITED = get_project_root() / "tests" / "data"

@pytest.fixture
def session_factory():
  clear_mappers()
  engine = create_engine(TEST_DATABASE_URI_IN_MEMORY)
  metadata.create_all(engine)
  for table in reversed(metadata.sorted_tables):
    engine.execute(table.delete())
  map_model_to_tables()
  session_factory = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=True
  )
  repo_instance = database_repo.SqlAlchemyRepository(session_factory)
  repo_populate.populate(
    TEST_DATA_PATH_DATABASE_FULL,
    repo_instance,
  )
  yield session_factory
  metadata.drop_all(engine)

@pytest.fixture
def empty_session():
  clear_mappers()
  engine = create_engine(TEST_DATABASE_URI_IN_MEMORY)
  metadata.create_all(engine)
  for table in reversed(metadata.sorted_tables):
    engine.execute(table.delete())
  map_model_to_tables()
  session_factory = sessionmaker(bind=engine)
  yield session_factory()
  metadata.drop_all(engine)


@pytest.fixture
def database_engine():
  clear_mappers()
  engine = create_engine(TEST_DATABASE_URI_FILE)
  metadata.create_all(engine)
  for table in reversed(metadata.sorted_tables):
    engine.execute(table.delete())
  map_model_to_tables()
  session_factory = sessionmaker(
    bind=engine,
    autoflush=True,
    autocommit=False
  )
  repo_instance = database_repo.SqlAlchemyRepository(session_factory)
  repo_populate.populate(
    TEST_DATA_PATH_DATABASE_LIMITED,
    repo_instance,
  )
  yield engine
  metadata.drop_all(engine)
