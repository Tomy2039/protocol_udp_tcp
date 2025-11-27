import socket

HOST = "127.0.0.1"
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.connect((HOST, PORT))
    print("Conectado al servidor TCP...")
    mensaje = cliente.recv(1024)
    print("Mensaje recibido:", mensaje.decode())
    print("Conexión finalizada.")
