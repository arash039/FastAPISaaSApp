import pytest
from passlib.context import CryptContext
from sqlalchemy import create_engine, QueuePool
from sqlalchemy.orm import sessionmaker
from models import Base, User, Role

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@pytest.fixture
def session():
	engine = create_engine(
		"sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=QueuePool,
    )

	session_local = sessionmaker(engine)
	db_session = session_local()
	Base.metadata.create_all(bind=engine)
	yield db_session
	Base.metadata.drop_all(bind=engine)
	db_session.close()

@pytest.fixture(scope="function")
def fill_database_session(session):
	session.add(
		User(
			username = "ar",
			email = "ar@gmail.com",
			hashed_password = pwd_context.hash("ar12345"),
			role = Role.premium
		)
	)

	session.add(
		User(
			username = "normal",
			email = "normal@gmail.com",
			hashed_password = pwd_context.hash("12345"),
			role = Role.basic
		)
	)
	session.commit()
	yield session