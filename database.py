from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    #sqllite only allows 1 thread at a time, but fastapi allows multiple requests across thread.
    #so we disable that restriction
    connect_args={"check_same_thread": False},
)




#SessionLocal - a factory that creates database session, a seesion is transaction with the db each requests gets it session
#here we make everythng false bcz we want to control things when changes happen and this is a standard fastapi standard
#a session is a logical, stateful connection between a client application and a database server
# session is Used to run queries (SELECT, INSERT, UPDATE, DELETE)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)




#sql alchemy inheritance
class Base(DeclarativeBase):
    pass

#dependency func, that provides sessions to route 
#FastAPI treats this as a dependency with cleanup, Create DB session, yield db → give it to route
# After route finishes → cleanup happens automatically


#A database session is a temporary connection used to talk to the database.
#Dependency Injection means you don’t create what you need — it is provided to you.





#dependency injection used to tell system, hey, this route need a db session to work
# instead create a route, we declare that need a route and fastAPI provides one for us
def get_db():
    with SessionLocal() as db:#context manager
        yield db#FastAPI treats this as a dependency with cleanup