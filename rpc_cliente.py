# rpc_cliente.py
# Cliente RPC que solicita un número al usuario e invoca cuadrado() remotamente.

import xmlrpc.client

HOST = '127.0.0.1'
PORT = 8000

def iniciar_cliente_rpc():
    try:
        proxy = xmlrpc.client.ServerProxy(
            f'http://{HOST}:{PORT}/RPC2',
            allow_none=True
        )

        entrada = input('[RPC-CLIENTE] Ingresa un número entero: ')
        numero = int(entrada)

        # Llamada remota  
        resultado = proxy.cuadrado(numero)

        print(f'[RPC-CLIENTE] El cuadrado de {numero} es: {resultado}')

    except xmlrpc.client.Fault as fault:
        print(f'[ERROR RPC] Fallo del servidor: {fault.faultString}')
    except ConnectionRefusedError:
        print('[ERROR] No se pudo conectar. ¿Está el servidor RPC activo?')
    except ValueError:
        print('[ERROR] Por favor ingresa un número entero válido.')
    except Exception as e:
        print(f'[ERROR] {e}')

if __name__ == '__main__':
    iniciar_cliente_rpc()
