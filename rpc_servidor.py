# rpc_servidor.py
# Servidor RPC que expone la función cuadrado(n) para llamadas remotas.

from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

HOST = '127.0.0.1'
PORT = 8000

# Restringe el endpoint a /RPC2 (buena práctica de seguridad)
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ('/RPC2',)

# ── Función remota ────────────────────────────────────────────────────────────
def cuadrado(numero):
    """Recibe un número entero y devuelve su cuadrado."""
    if not isinstance(numero, (int, float)):
        raise ValueError('El argumento debe ser un número entero o decimal.')
    resultado = numero ** 2
    print(f'[RPC-SERVIDOR] cuadrado({numero}) = {resultado}')
    return resultado

# ── Inicio del servidor ───────────────────────────────────────────────────────
def iniciar_servidor_rpc():
    with SimpleXMLRPCServer(
        (HOST, PORT),
        requestHandler=RequestHandler,
        logRequests=True
    ) as servidor:
        servidor.register_introspection_functions()   # expone system.listMethods, etc.
        servidor.register_function(cuadrado, 'cuadrado')

        print(f'[RPC-SERVIDOR] Servidor XML-RPC activo en http://{HOST}:{PORT}/RPC2')
        print('[RPC-SERVIDOR] Función registrada: cuadrado(n)')
        print('[RPC-SERVIDOR] Esperando llamadas remotas... (Ctrl+C para detener)\n')
        servidor.serve_forever()

if __name__ == '__main__':
    iniciar_servidor_rpc()
