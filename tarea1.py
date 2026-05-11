from flask import Flask
from flask_socketio import SocketIO, send
import os
from eventlet.green.threading import Event

app = Flask(__name__)
socket = SocketIO(app, cors_allowed_origins="*")

mensajeEvento = Event()
ultimoMensaje = ""

@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <title>Chat estilo WhatsApp</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <style>
            body { background-color: #e5ddd5; }
            #chat {
                border: 1px solid #ccc;
                border-radius: 10px;
                padding: 10px;
                height: 400px;
                overflow-y: scroll;
                background: #fff;
            }
            .mensaje {
                max-width: 70%;
                padding: 8px 12px;
                border-radius: 15px;
                margin: 5px;
                display: inline-block;
                clear: both;
            }
            .mensaje-yo {
                background-color: #dcf8c6;
                float: right;
                text-align: right;
            }
            .mensaje-otro {
                background-color: #f1f0f0;
                float: left;
                text-align: left;
            }
        </style>
    </head>
    <body class="container mt-4">
        <h2 class="text-success mb-4">💬 Chat estilo WhatsApp</h2>

        <div class="mb-3">
            <input type="text" id="nombre" class="form-control" placeholder="Ingrese su nombre">
            <button class="btn btn-success mt-2" onclick="guardarNombre()">Entrar</button>
        </div>

        <div id="chat" class="mb-3"></div>

        <div class="input-group">
            <input type="text" id="mensaje" class="form-control" placeholder="Escriba un mensaje">
            <button class="btn btn-primary" onclick="enviar()">Enviar</button>
        </div>

        <script src="https://cdn.socket.io/4.0.0/socket.io.min.js"></script>
        <script>
            var socket = io();
            var nombre = "";

            function guardarNombre(){
                nombre = document.getElementById("nombre").value;
            }

            function enviar(){
                var mensaje = document.getElementById("mensaje").value;
                if(nombre === ""){
                    alert("Primero ingrese su nombre");
                    return;
                }
                socket.send(nombre + ": " + mensaje);
                document.getElementById("mensaje").value = "";
            }

            socket.on("message", function(mensaje){
                var chat = document.getElementById("chat");
                var partes = mensaje.split(": ");
                var remitente = partes[0];
                var texto = partes.slice(1).join(": ");

                var clase = (remitente === nombre) ? "mensaje mensaje-yo" : "mensaje mensaje-otro";
                chat.innerHTML += "<div class='" + clase + "'><strong>" + remitente + ":</strong> " + texto + "</div><br>";
                chat.scrollTop = chat.scrollHeight;
            });
        </script>
    </body>
    </html>
    """

@socket.on("message")
def conexionMensaje(mensaje):
    global ultimoMensaje
    ultimoMensaje = mensaje
    send(mensaje, broadcast=True)
    mensajeEvento.clear()

if __name__ == "__main__":
    puerto = int(os.environ.get("puerto", 5000))
    socket.run(app, host="0.0.0.0", port=puerto)
