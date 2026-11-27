from flask import Flask, render_template
from flask import url_for

#Estos primeros pasos con UskoKruM2010, al final de este video esta la conexion a la bd mysql
#https://www.youtube.com/watch?v=-1DmVCPB6H8
#El otro video es el de Develotek. LAS RUTAS ESTAN EN EL min 29:18, https://www.youtube.com/watch?v=TjaG7243BF0
"""
- Para ejecutar el script teclea directamente: python app.py (mira que no hay una carpeta app)
- Cuando existe la carpeta app, entonces debes teclear: python .\app\app.py
"""

#Informacion que se muestra en la pagina principal
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('inicio/index.html')

#Paginas de la barra de menú
@app.route('/blog')
def blog():
    return render_template('inicio/blog.html')
@app.route('/mi_hospital')
def mi_hospital():
    return render_template('inicio/mi_hospital.html')
@app.route('/profesional')
def profesional():
    return render_template('inicio/profesional.html')
@app.route('/teleconsulta')
def teleconsulta():
    return render_template('inicio/teleconsulta.html')

#Paginas de la pagina principal
@app.route('/mi_agenda')
def mi_agenda():
    return render_template('inicio/mi_agenda.html')
@app.route('/gin_obs')
def gin_obs():
    return render_template('inicio/gin_obs.html')
@app.route('/videolap')
def videolap():
    return render_template('inicio/videolap.html')
@app.route('/salud_tic')
def salud_tic():
    return render_template('inicio/salud_tic.html')
@app.route('/destacado')
def destacado():
    return render_template('inicio/destacado.html')

#Temas del contenido de ginecología
@app.route('/miomatosis')
def miomatosis():
    return render_template('temas/gin/miomatosis.html')

#Temas del contenido de obstetricia
@app.route('/preeclampsia')
def preeclampsia():
    return render_template('temas/obs/preeclampsia.html')

#Temas de contenido de endocrinología
@app.route('/amenorreas')
def amenorreas():
    return render_template('temas/endocrino/amenorreas.html')
@app.route('/cmn')
def cmn():
    return render_template('temas/endocrino/cmn.html')

if __name__ == '__main__':
    app.run(debug=True)