import os

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///database.db")
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
Base = declarative_base()


class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    tipo = Column(String, nullable=False)

    def as_dict(self):
        return {"id": self.id, "nome": self.nome, "tipo": self.tipo}


def criar_tabelas():
    Base.metadata.create_all(engine)


def inserir_usuario(nome_usuario, tipo_usuario):
    if not nome_usuario or not tipo_usuario:
        raise ValueError("Nome e tipo são obrigatórios")

    with Session() as session:
        usuario = Usuario(nome=nome_usuario, tipo=tipo_usuario)
        session.add(usuario)
        session.commit()
        session.refresh(usuario)
        return usuario.as_dict()


def selecionar_usuarios(nome_usuario=""):
    with Session() as session:
        consulta = session.query(Usuario)
        if nome_usuario:
            consulta = consulta.filter(Usuario.nome == nome_usuario)
        return [usuario.as_dict() for usuario in consulta.order_by(Usuario.id).all()]


def atualizar_nome_usuario(id_usuario, nome_usuario):
    if not id_usuario or not nome_usuario:
        raise ValueError("ID e novo nome são obrigatórios")

    with Session() as session:
        usuario = session.query(Usuario).filter(Usuario.id == id_usuario).first()
        if usuario is None:
            return False
        usuario.nome = nome_usuario
        session.commit()
        return True


def deletar_usuario(id_usuario):
    if not id_usuario:
        raise ValueError("ID é obrigatório")

    with Session() as session:
        usuario = session.query(Usuario).filter(Usuario.id == id_usuario).first()
        if usuario is None:
            return False
        session.delete(usuario)
        session.commit()
        return True


if __name__ == "__main__":
    criar_tabelas()
    print("Banco de dados pronto:", DATABASE_URL)
