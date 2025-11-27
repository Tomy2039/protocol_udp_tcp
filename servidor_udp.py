import socket

HOST = "0.0.0.0"
PORT = 9090

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:
    servidor.bind((HOST, PORT))
    print(f"Servidor UDP esperando mensajes en el puerto {PORT}...")
    while True:
        datos, addr = servidor.recvfrom(1024)
        print("Mensaje recibido de", addr, "-", datos.decode())
        servidor.sendto(b"Mensaje recibido correctamente", addr)
