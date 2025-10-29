from flask import Flask, render_template, request, redirect, url_for, flash, session
import random
import os

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_muy_segura_aqui'

# Simulación de base de datos en memoria (en producción usarías una base de datos real)
users_db = {}

@app.route('/')
def index():
    if 'user_name' not in session:
        return redirect(url_for('login'))
    
    return render_template('index.html', 
                         user_name=session['user_name'],
                         random_value=random.randint(1, 100))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        correo = request.form['correo']
        password = request.form['password']
        
        # Verificar credenciales (en producción usarías hash)
        if correo in users_db and users_db[correo]['password'] == password:
            session['user_name'] = users_db[correo]['nombre']
            flash('Login exitoso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Credenciales incorrectas', 'danger')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nombre = request.form['nombre']
        correo = request.form['correo']
        telefono = request.form['telefono']
        password = request.form['password']
        
        if correo in users_db:
            flash('El correo ya está registrado', 'danger')
        else:
            users_db[correo] = {
                'nombre': nombre,
                'telefono': telefono,
                'password': password
            }
            flash('Registro exitoso! Ahora puedes iniciar sesión', 'success')
            return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user_name', None)
    flash('Sesión cerrada correctamente', 'info')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
