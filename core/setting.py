from sqlalchemy import create_engine
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.orm import mapped_column
from typing import Annotated
import enum
import sys
load_dotenv()
path = sys.path[1].replace("\\", "/")
path = path.replace("api", "core")
id_type = Annotated[int, mapped_column(primary_key=True)]
url = fr"sqlite:///{path}/database.db"
engine = create_engine(url=url, echo=False)
class Base(DeclarativeBase):
    ...
session = sessionmaker(engine)
class OrderStatus(enum.Enum):
    on_way = "on_way"
    waiting = "waiting"
    completed = "completed"

class DriverStatus(enum.Enum):
    active = "active"
    banned = "banned"

class Rate(int, enum.Enum):
    one = 1
    two = 2
    three = 3
    four = 4
    five = 5