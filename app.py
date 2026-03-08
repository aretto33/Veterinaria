from flask import Flask, render_template

#Sección de ruta de la app principal de Veterinaria
app = Flask(__name__) 
@app.route("/")
def inicio():
    return render_template("index.html")

#Sección para acceder a la aplicación
@app.route("/login")
def login():
    return render_template("login.html")

#Seccón para crear ß
@app.route("/new_user")
def new_user():
    return render_template("new_user.html")

@app.route("/register_vet")
def register_vet():
    return render_template("register_vet.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

if __name__ == "__main__":
    
    app.run(debug=True) 
