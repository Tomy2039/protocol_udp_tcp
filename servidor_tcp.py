import socket

HOST = "0.0.0.0"
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORT))
    servidor.listen(1)
    print(f"Servidor TCP escuchando en el puerto {PORT}...")
    conn, addr = servidor.accept()
    with conn:
        print("Conexión establecida desde", addr)
        conn.sendall(b"Bienvenido al servidor TCP!")
        print("Mensaje enviado, cerrando conexión")
    print("Conexión cerrada")
