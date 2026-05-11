import socket
import threading

host="0.0.0.0"
puerto=5000

cliente=[192.168.172.254]

def enviarMensajeTodos(mensaje,clienteactual):
    for cliente in cliente:
        if cliente !=clienteactual:
           try:
               cliente.send(mensaje)
           except:
               clientes.remove(cliente)

def manejarCliente(cliente):
    while True:
        try:
            mensaje=cliente.recv(1024)
            if mensaje:
                enviarMensajeTodos(mensaje,cliente)
        except:
            clientes.remove(cliente)
            cliente.close()
            break


def iniciarServidor():
    servidor=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    servidor.bing((host,puerto))
    servidor.listen()
    print("Servidor Activo escuchado solicitudes...")
    while True:
        cliente,direcciones=servidor.accept()
        print ("Servidor conectada con las ips")
        clientes.apped(cliente)
        hilo=threading.Thread(target=manejarCliente,args=(cliente,))
        hilo.star()