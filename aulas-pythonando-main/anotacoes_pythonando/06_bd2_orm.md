# 💾 Módulo 06: BD 2| ORM | SQLModel

## O que é o SQLModel?
SQLModel é uma biblioteca Python desenvolvida para facilitar a interação com bancos de dados SQL usando objetos Python. 
Ela combina o poder do SQLAlchemy (para operações em bancos relacionais) com a validação de dados do Pydantic.

* **Unificação de Modelos:** SQLModel permite que você defina modelos de dados que servem tanto para validação quanto
para persistência no banco, eliminando a necessidade de duplicar código entre modelos de banco e modelos de validação.

* **Produtividade:** A sintaxe clara, baseada em anotações de tipo do Python, reduz erros e acelera o desenvolvimento.

* **Integração com FastAPI:** O autor do SQLModel é o mesmo do FastAPI, garantindo integração perfeita para
desenvolvimento de APIs modernas, com documentação automática e validação de dados embutida.

* **Modernização do Ecossistema Python:** SQLModel representa uma evolução no gerenciamento de bancos de dados em Python, 
alinhando-se com as melhores práticas e recursos modernos da linguagem.

---

## Type Hints e Pydantic.mp4
O Pydantic é a biblioteca padrão do Python para validação de dados e gerenciamento de configurações usando type hints.

* **Conversão automática de tipos:**  Se um campo espera um int e recebe "28", o Pydantic converte o valor automaticamente quando for seguro fazer isso.

* **Validações avançadas:** Com a função `Field` e o decorador `@field_validator`, você define regras como tamanho mínimo/máximo de texto, expressões regulares ou lógicas personalizadas

* **Serialização nativa:** Métodos como `.model_dump()` transformam o objeto de volta em dicionário Python, enquanto `.model_dump_json()` gera uma string JSON pronta para uso.

* **Erros agrupados:** Ao validar um payload grande, ele aponta todos os campos inválidos de uma só vez, em vez de parar no primeiro erro.

### Exemplo Prático
Você cria uma classe que herda de BaseModel e define os atributos com seus respectivos tipos:
```python
from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):
    name: str
    age: int = Field(gt=0)  # Deve ser maior que zero
    email: str

# 1. Dados válidos (com conversão automática)
data = {"name": "Ana", "age": "28", "email": "ana@gmail.com"}
user_valid = User(**data)
print(user_valid.age)  # Saída: 28 (converteu string para int automaticamente)

# 2. Dados inválidos
try:
    User(nome="João", idade=-5, email="email-invalido")
except ValidationError as e:
    print(e.errors())  # Lista detalhada de todos os erros encontrados

# 3. Serialização
user_valid.json()  # Serializa os dados para um json
```

---

## Models SQLModel
```python
from typing import Optional

from sqlmodel import Field, SQLModel, create_engine


class Courses(SQLModel, table = True):
    id: int = Field(primary_key= True)
    name: str
    descripion: Optional[str]
    course_load: int
    exercises: int

engine = create_engine("sqlite:///m05_meu_banco.db", echo = True)
SQLModel.metadata.create_all(engine)

```
>**Boas Praticas:** dentro de models escreva apenas o necesserio para a criação e representação das tabelas.

---

## Viwes SQLModel
```python
from models import Courses, engine
from sqlmodel import Session, select, or_

data = {"name": "python Full AI", "descripion": "Aprenda a uasr AI com python", "course_load": 90, "exercises": 100}
course_1 = Courses(**data)

# Adicionando valores na tabela:
with Session(engine) as session:
    session.add(course_1) 
    session.commit()

# Buscando informações na tabela: 
with Session(engine) as session:
    statement = select(Curses)
    results = session.exect(statemant).all()
    for result in results:
        print(result.name)  # retorna os nomes dos cursos

# Buscando usando and: 
with Session(engine) as session:
    statement = select(Curses).where(Courses.name == Python Full).where(Courses.exercises == 100) # Seleciona as informações como no metodo 'and'
    results = session.exect(statemant).all()
    print(results)  # Python Full

# Buscando usando or: 
with Session(engine) as session:
    statement = select(Curses).where(or_(Courses.course.load >= 50, Courses.exercises == 100)) # Seleciona as informações como no metodo 'or'
    results = session.exect(statemant).all()
    print(results)  # Retorna todas as informações que passarem pela seleção do metodo or

```
>**Boas Praticas:** dentro de viwes escreva apenas o necesserio para a logica, criação de dados e atualização das tabelas.

---
