# Importación de dependencias
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from multiprocessing import Process, Queue
import cv2
import os
import time

# === Función de detección de rostros ===
def tareaN(path_imagen, cola):
    print("Procesando imagen...")

    # Cargar clasificador Haar
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

    # Leer imagen
    img = cv2.imread(path_imagen)
    grises = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detectar rostros
    rostros = face_cascade.detectMultiScale(grises, scaleFactor=1.3, minNeighbors=5)

    # Dibujar rectángulos
    for (x, y, w, h) in rostros:
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)

    # Guardar imagen procesada
    salida = "resultado.jpg"
    cv2.imwrite(salida, img)

    # Enviar nombre del archivo a la cola
    cola.put(salida)

# === Función que verifica resultados ===
async def verificacion(update: Update, cola: Queue):
    while cola.empty():
        print("Esperando resultado...")
        time.sleep(1)
    resultado = cola.get()
    await update.message.reply_photo(photo=open(resultado, "rb"))
    os.remove(resultado)  # Eliminar archivo temporal

# === Función principal de respuesta ===
async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    archivo = await update.message.photo[-1].get_file()
    nombre = "temp.jpg"
    await archivo.download_to_drive(nombre)

    cola = Queue()
    proceso = Process(target=tareaN, args=(nombre, cola))
    proceso.start()

    await update.message.reply_text("Procesando imagen...")

    # Crear tarea asíncrona para verificar resultados
    context.application.create_task(verificacion(update, cola))

    proceso.join()
    os.remove(nombre)  # Eliminar imagen original

# === Configuración del bot ===
tokenTelegram = "8714287310:AAHxSBhNi2J8Jy_wLFb4k2y3jKbuNR4InRk"  # Reemplaza con tu token real de BotFather
app = ApplicationBuilder().token(tokenTelegram).build()

# Manejar mensajes de imágenes
app.add_handler(MessageHandler(filters.PHOTO, responder))

print("Bot Iniciado...")
app.run_polling()


