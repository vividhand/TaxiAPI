from models import *
from .setting import Base, engine
Base.metadata.create_all(engine)
