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
from sqlmodel import Session, select, or_, delete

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
    statement = select(Courses).where(or_(Courses.course.load >= 50, Courses.exercises == 100)) # Seleciona as informações como no metodo 'or'
    results = session.exect(statemant).all()
    print(results)  # Retorna todas as informações que passarem pela seleção do metodo or

# limitando as buscas:
n_pages = 3
with Session(engine) as session:
    statement = select(Curses).offset(n_pages * 10).limit(10) # offset > de onde comessa / limit > quantos indixes voce quer.
    results = session.exect(statemant).all()
    print(results)  # retorna 10 indexes da pagina selecionada

# atualizando dados na tabela:
with Session(engine) as session:
    statement = select(Curses).where(Curse.id == 1) # seleciona a possicao da tabela você vai atualizar
    results = session.exect(statemant).first()
    results.name = "Arcane" # sleciona as colunas e faz as alteracoes
    session.add(results)
    session.commit()        
    session.refresh(results) # salva as alteracoes no banco

# atualizando varios dados na tabela:
with Session(engine) as session:
    statement = select(Curses).limit(10) # seleciona quantos daos vao ser alterados
    results = session.exect(statemant).all()
    for i in results:
        i.course_load = 10 # sleciona as colunas e faz as alteracoes
        session.add(i)
    session.commit()       

# deletando dados na tabela:
with Session(engine) as session:
    statement = select(Curses).where(Curses.id == 1) # seleciona a possicao da tabela você vai deletar
    results = session.exect(statemant).first()

    session.delete()
    session.commit()

# deletando dados em masa na tabela:
with Session(engine) as session:
    session.exect(delete(Curses).where(Curses.course_load < 20)) # pode se usar o where para dar condicoes
    session.commit()

```
>**Boas Praticas:** dentro de viwes escreva apenas o necesserio para a logica, criação de dados e atualização das tabelas.
>**atualização em massa:** para melhor performace use `bulk_save_objects()` ao inves do `add()`. duvidas rever aula 12 de BD2

### Busca Binaria
Busca binária é um algoritmo de divisão e conquista que encontra um elemento em uma lista ou array ordenado dividindo o intervalo de busca pela metade a cada passo.

* pode se criar uma tabela secundaria, alem da id, ordenada pela coluna na qual desejamos realizar a busca, conseguimos tornar essa operação muito mais eficiente.

* **Vantagens:** alta performance na leitura.

* **Desvantagens:** O primeiro é o aumento no uso de memória e as inserções se tornam mais lentas.
```python
# em models na criação das tabelas:
class Courses(SQLModel, table = True):
    id: int = Field(primary_key= True)
    name: str = Field(index = True) # Cria uma segunda tabela da coluna nome.
```

---

## Relacionamento entre tabelas
```python
# models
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

# viwels
from models import Team, Hero, engine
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

```

---
