from sqlmodel import Field, Relationship, SQLModel, create_engine


class Team(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True)

    heroes: list["Hero"] = Relationship(back_populates="team") # relaciona 2 bancos de dados.

class Hero(SQLModel, table = True):
    id: int = Field(primary_key= True)
    name: str = Field(index=True)
    age: int = Field(default=None, index=True)

    team_id: int = Field(foreign_key="team.id") # corelacina a coluna team_id com a coluna id da segunda tabela / mesmo que a clase use inicial em maisculo se ultiza aqui em minusculo.
    team: Team | None = Relationship(back_populates="heroes") # relaciona 2 bancos de dados.

engine = create_engine("sqlite:///m05_banco_relacionado.db", echo = True)
SQLModel.metadata.create_all(engine)
