from flask import Flask, render_template, request
from datetime import datetime,date
from models import db,trabajador,registrohorario

app=Flask(__name__)
app.config.from_pyfile('config.py')
db.init_app(app)

@app.route('/')
def inicio():
    return render_template('inicio.html')

@app.route('/ingreso', methods=['POST','GET'])
def ingreso():
    
    if request.method=='POST':
        legajo=request.form['legajo']
        dni=request.form['dni']
        depen=request.form['dependencia']
        traba=trabajador.query.filter_by(legajo=legajo).first()
        if traba is not None and traba.dni[-4:]==dni:
                dia=date.today()
                entrada=registrohorario.query.filter_by(idtrabajador=traba.id,fecha=dia).first()
                if entrada is not None:
                    html=render_template('error.html',error="Error! Ya registro su entrada hoy")
                else:
                    registro=registrohorario(fecha=dia,horaentrada=datetime.now().time(),horasalida=None,dependencia=depen,idtrabajador=traba.id)
                    db.session.add(registro)
                    db.session.commit()
                    html=render_template('exito.html',exito="Horario de entrada registrado con exito!")
        else:
            return render_template('error.html',error="No existe ningun trabajador con esos datos")
    else:
        return render_template('ingreso.html')
    return html
    
    

@app.route('/salida', methods=['POST','GET'])
def salida():
    if request.method=='POST':
        legajo=request.form['legajo']
        dni=request.form['dni']
        traba=trabajador.query.filter_by(legajo=legajo).first()
        if traba is not None and traba.dni[-4:]==dni:
                dia=date.today()
                entrada=registrohorario.query.filter_by(idtrabajador=traba.id,fecha=dia).first()
                if entrada is not None:
                    html=render_template('confirmacion.html', traba=traba, entrada=entrada)
                else:
                    html=render_template('error.html',error="¡Error! No tiene un registro de entrada el dia de hoy")                
        else:
            html=render_template('error.html',error="No existe ningun trabajador con esos datos")
    else:
        html=render_template('salida.html')
    return html

@app.route('/confirmacion', methods=['POST','GET'])
def confirmacion():
    if request.method=='POST':
        idRegHorario=request.form['idRegHor']
        entrada=registrohorario.query.get(idRegHorario)
        if entrada.horasalida is None:
            entrada.horasalida=datetime.now().time()
            db.session.commit()
            html=render_template('exito.html',exito="Horario de salida registrado con exito!")
        else:
            html=render_template('error.html', error="¡Error! Ya registró su horario de salida hoy")
    else:
        html=render_template('confirmacion.html')
    return html

@app.route('/informe', methods=['POST','GET'])
def informe():
    if request.method=='POST':
        legajo=request.form['legajo']
        dni=request.form['dni']
        fechaIni=request.form['fechaI']
        fechaFin=request.form['fechaF']
        traba=trabajador.query.filter_by(legajo=legajo).first()
        if traba is None or traba.dni[-4:]!=dni:
            return render_template('error.html',error="¡Error! Trabajador no encontrado")
        try:
            fechaDesde=datetime.strptime(fechaIni,'%Y-%m-%d').date()
            fechaHasta=datetime.strptime(fechaFin,'%Y-%m-%d').date()
        except ValueError:
            return render_template('error.html',error="¡Error! Ingrese una fecha valida invalidas")
        registroH=registrohorario.query.filter(registrohorario.idtrabajador==traba.id, registrohorario.fecha>=fechaDesde, registrohorario.fecha<=fechaHasta).order_by(registrohorario.fecha.asc()).all()
        return render_template('informeRes.html',traba=traba,registroH=registroH)
    else:
        return render_template('informe.html', date=date)
    return html

if __name__=='__main__':
    app.run(debug=True)