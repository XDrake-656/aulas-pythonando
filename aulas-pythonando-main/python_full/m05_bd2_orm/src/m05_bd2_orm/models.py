from typing import Optional

from sqlmodel import Field, SQLModel, create_engine


class Courses(SQLModel, table = True):
    id: int = Field(primary_key= True)
    name: str
    descripion: Optional[str]  # noqa: UP045
    course_load: int
    exercises: int

engine = create_engine("sqlite:///m05_meu_banco.db", echo = True)
SQLModel.metadata.create_all(engine)
