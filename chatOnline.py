from flask import Flask, render_template
from flask_socketio import SocketIO, send
import os

app = Flask(__name__)
socketio = SocketIO(app, async_mode="threading", cors_allowed_origins="*")  # estable en Windows

ultimoMensaje = ""

@app.route("/")
def index():
    return render_template("formulario.html")

@socketio.on("message")
def conexionMensaje(mensaje):
    global ultimoMensaje
    ultimoMensaje = mensaje
    send(mensaje, broadcast=True)

if __name__ == "__main__":
    puerto = int(os.environ.get("puerto", 5001))  # usa puerto 5001
    socketio.run(app, host="0.0.0.0", port=puerto)
