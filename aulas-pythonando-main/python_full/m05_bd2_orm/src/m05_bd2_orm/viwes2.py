from models2 import Hero, Team, engine
from sqlmodel import Session

with Session(engine) as session:
    marvel = Team(name="Marvel")
    dc = Team(name="DC")
    session.add(marvel)
    session.add(dc)
    session.commit()

    hero_iron_man = Hero(name="Iron man", age=40, team_id=marvel.id)
    session.add(hero_iron_man)
    session.commit()
    session.refresh(hero_iron_man)

    print(hero_iron_man)   
    print(hero_iron_man.team.name)
