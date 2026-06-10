# socket_servidor.py
# Actividad #5 - Comunicación Distribuida con Sockets
# Servidor TCP que espera conexiones, lee mensajes y responde con confirmación.

import socket

HOST = '127.0.0.1'   
PORT = 65432          

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        
        # Permite reutilizar el puerto inmediatamente tras cerrar el servidor
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f'[SERVIDOR] Escuchando en {HOST}:{PORT}...')
        print('[SERVIDOR] Esperando conexión de un cliente...\n')

        conn, addr = s.accept()
        with conn:
            print(f'[SERVIDOR] Conexión establecida con {addr}')
            while True:
                datos = conn.recv(1024)
                if not datos:
                    break
                mensaje = datos.decode('utf-8')
                print(f'[SERVIDOR] Mensaje recibido: "{mensaje}"')
                respuesta = f'CONFIRMADO: Mensaje recibido correctamente.'
                conn.sendall(respuesta.encode('utf-8'))

        print('\n[SERVIDOR] Conexión cerrada.')

if __name__ == '__main__':
    iniciar_servidor()
