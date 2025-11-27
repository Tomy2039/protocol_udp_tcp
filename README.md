# 📘 **– Práctica de Laboratorio Nº2: TCP y UDP**

## 🧩 **Descripción de la práctica**

Esta actividad tiene como objetivo comprender el funcionamiento de la comunicación cliente-servidor utilizando los protocolos **TCP** y **UDP**, analizando sus diferencias, la gestión de puertos y el comportamiento en la capa de transporte del modelo OSI.

La práctica incluye:

- Implementación de servidores y clientes en Python.
- Ejecución y observación de los mensajes intercambiados.
- Comparación entre TCP y UDP.
- Uso de Wireshark para observar paquetes capturados.

---

# ⚙️ **Parte 1 – Comunicación mediante TCP**

### **Archivos utilizados**

- `servidor_tcp.py`
- `cliente_tcp.py`

### **Evidencia de ejecución**

### **Servidor TCP**

![Servidor TCP](servidores.png)

### **Cliente TCP**

![Cliente TCP](cliente.png)

---

# 📡 **Parte 2 – Comunicación mediante UDP**

### **Archivos utilizados**

- `servidor_udp.py`
- `cliente_udp.py`

### **Evidencia esperada**

El servidor UDP debe mostrar los mensajes recibidos, y el cliente obtiene una respuesta sin establecer una conexión persistente.

---

# 🔍 **Parte 3 – Comparación entre TCP y UDP**

### **1. Diferencias entre TCP y UDP**

| Característica       | TCP                            | UDP                     |
| -------------------- | ------------------------------ | ----------------------- |
| Tipo de comunicación | Orientado a conexión           | No orientado a conexión |
| Confiabilidad        | Alta, garantiza entrega        | Baja, sin garantía      |
| Orden de paquetes    | Garantizado                    | No garantizado          |
| Velocidad            | Más lento                      | Más rápido              |
| Uso típico           | Transferencia de archivos, web | Streaming, gaming, VoIP |

---

### **2. ¿Qué ocurre si el cliente UDP envía un mensaje con el servidor apagado?**

El mensaje **se pierde**, ya que UDP no verifica si el servidor está disponible y no genera error.
En TCP, en cambio, habría un mensaje de "connection refused".

---

### **3. ¿Qué protocolo es más adecuado para video en tiempo real? ¿Por qué?**

**UDP**, porque:

- Permite transmisiones rápidas.
- No reenvía paquetes perdidos para evitar retrasos.
- La prioridad es la continuidad, no la integridad absoluta.

---

# 🛰️ **Observación con Wireshark**

Filtros sugeridos:

- Para TCP:

  ```
  tcp.port == 8080
  ```

- Para UDP:

  ```
  udp.port == 9090
  ```

En TCP se visualiza el **handshake**: SYN → SYN/ACK → ACK
En UDP se observan datagramas enviados sin establecimiento de conexión.

---

# 🧾 **Conclusiones**

A partir de esta práctica, se identificaron las principales diferencias entre TCP y UDP en cuanto a conexión, confiabilidad y velocidad. Asimismo, se comprendió el uso de puertos, el funcionamiento de la capa de transporte y cómo monitorear estos protocolos mediante herramientas como Wireshark.
