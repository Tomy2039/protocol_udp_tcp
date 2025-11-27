import socket

HOST = "127.0.0.1"
PORT = 9090

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:
    servidor_addr = (HOST, PORT)
    cliente.sendto(b"Hola servidor UDP!", servidor_addr)
    datos, _ = cliente.recvfrom(1024)
    print("Respuesta del servidor:", datos.decode())
