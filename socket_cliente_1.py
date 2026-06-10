# socket_cliente.py
# Actividad #5 - Comunicación Distribuida con Sockets
# Cliente TCP que se conecta al servidor, envía un mensaje y espera confirmación.

import socket

HOST = '127.0.0.1'   # Dirección del servidor
PORT = 65432          # Puerto del servidor

def iniciar_cliente():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
            print(f'[CLIENTE] Conectado al servidor {HOST}:{PORT}')

            mensaje = input('[CLIENTE] Escribe tu mensaje: ')
            s.sendall(mensaje.encode('utf-8'))

            respuesta = s.recv(1024).decode('utf-8')
            print(f'[CLIENTE] Respuesta del servidor: {respuesta}')

        except ConnectionRefusedError:
            print('[ERROR] No se pudo conectar. ¿Está el servidor activo?')
        except Exception as e:
            print(f'[ERROR] {e}')

if __name__ == '__main__':
    iniciar_cliente()
