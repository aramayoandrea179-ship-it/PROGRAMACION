import cv2, os
from telegram.ext import Application, CommandHandler, MessageHandler, filters

TOKEN = "8090589424:AAGa2IEBY1otXUBOXTmVInb4XDg4FgWumQo"
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

async def start(update, context):
    await update.message.reply_text("Bot listo para pruebas de parámetros.")

async def procesar_imagen(update, context):
    foto = await update.message.photo[-1].get_file()
    ruta = "temp.jpg"
    await foto.download_to_drive(ruta)
    print("Imagen descargada:", ruta)

    img_original = cv2.imread(ruta)
    if img_original is None:
        print("Error: no se pudo leer la imagen")
        await update.message.reply_text("No se pudo procesar la imagen.")
        return

    gris = cv2.cvtColor(img_original, cv2.COLOR_BGR2GRAY)

    # tres combinaciones clave
    parametros = [(1.1,3),(1.3,5),(1.5,8)]
    for sf,mn in parametros:
        img = img_original.copy()
        rostros = face_cascade.detectMultiScale(gris, sf, mn)
        print(f"Parámetros sf={sf}, mn={mn} → rostros detectados: {len(rostros)}")
        for (x,y,w,h) in rostros:
            cv2.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)
        salida = f"resultado_sf{sf}_mn{mn}.jpg"
        cv2.imwrite(salida,img)
        await update.message.reply_photo(photo=open(salida,"rb"))
        os.remove(salida)

    os.remove(ruta)
    print("Archivos eliminados.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, procesar_imagen))
    print("Bot Iniciado...")
    app.run_polling()

if __name__=="__main__":
    main()
