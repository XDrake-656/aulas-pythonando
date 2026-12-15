import hashlib  # noqa: I001
from model import Person
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

def return_session():
    connection = "sqlite:///projeto2.db"
    engine = create_engine(connection, echo=True)
    Session = sessionmaker(bind=engine)
    return Session()

class ControllerSingUp:
    @classmethod
    def data_verify(cls, name, email, password):
        if len(name) > 50 or len(name) < 3:
            return 2
        if len(email) > 100 or len(email) < 9:
            return 3
        if len(password) > 100 or len(password) < 6:
            return 4
        
        return 1
    
    @classmethod
    def sing_up(cls, name, email, password):
        session = return_session()
        user = session.query(Person).filter(Person.email == email).all()

        if len(user) > 0:
            return 5

        data_verified = cls.data_verify(name, email, password)

        if data_verified != 1:
            return data_verified

        try:
            password = hashlib.sha256(password.encode()).hexdigest()
            p1 = Person(name=name, email=email, password=password)
            session.add(p1)
            session.commit()
            return 1
        
        except:
            return 3

class ControllerLogin:
    @classmethod
    def login(cls, email, password):
        session = return_session()
        password = hashlib.sha256(password.encode()).hexdigest()
        logged_in = session.query(Person).filter(Person.email == email).filter(Person.password == password).all()

        if len(logged_in) == 1:
            return {"logado": True, "id": logged_in[0].id}
        else:
            return False
