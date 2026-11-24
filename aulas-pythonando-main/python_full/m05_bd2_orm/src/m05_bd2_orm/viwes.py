from models import Courses, engine
from sqlmodel import Session

data = {"name": "python Full AI", "descripion": "Aprenda a uasr AI com python", "course_load": 90, "exercises": 100}
course_1 = Courses(**data)

with Session(engine) as session:
    session.add(course_1)
    session.commit()
