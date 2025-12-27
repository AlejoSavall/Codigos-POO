from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

class trabajador(db.Model):
    __tablename__="trabajador"
    id=db.Column(db.Integer, primary_key=True)
    nombre=db.Column(db.String(15), nullable=False)
    apellido=db.Column(db.String(15), nullable=False)
    dni=db.Column(db.Integer, unique=True, nullable=False)
    correo=db.Column(db.String(35), unique=True, nullable=False)
    legajo=db.Column(db.Integer, unique=True, nullable=False)
    horas=db.Column(db.Integer, nullable=False)
    funcion=db.Column(db.String(2), nullable=False)

class registrohorario(db.Model):
    __tablename__="registrohorario"
    id=db.Column(db.Integer, primary_key=True)
    fecha=db.Column(db.Date)
    horaentrada=db.Column(db.Time)
    horasalida=db.Column(db.Time)
    dependencia=db.Column(db.String(3), nullable=False)
    idtrabajador=db.Column(db.Integer, db.ForeignKey('trabajador.id'))


