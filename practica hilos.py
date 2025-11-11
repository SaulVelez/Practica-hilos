import threading
import time
import random

class Banco:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
        self.lock = threading.Lock()

    def retirar(self, cantidad, cliente_id):
        # TODO: Implementar retiro seguro con lock
        print(f" Cliente {cliente_id} intenta retirar ${cantidad}")
        
        # USO DEL LOCK para proteger la sección crítica
        with self.lock:
            print(f"  [Cliente {cliente_id} OBTIENE LOCK]")
            
            if self.saldo >= cantidad:
                # Simular procesamiento
                time.sleep(0.1)
                self.saldo -= cantidad
                print(f"  Cliente {cliente_id} retiro ${cantidad}. Saldo restante: ${self.saldo}")
                print(f"  [Cliente {cliente_id} LIBERA LOCK]")
                return True
            else:
                print(f"  Cliente {cliente_id} - Fondos insuficientes")
                print(f"  [Cliente {cliente_id} LIBERA LOCK]")
                return False

def cliente(banco, cliente_id, retiros):
    for intento in range(retiros):
        cantidad = random.randint(50, 200)
        banco.retirar(cantidad, cliente_id)
        time.sleep(random.uniform(0.1, 0.3))

# Configuration
saldo_inicial = 1000
num_clientes = 5
retiros_por_cliente = 4

banco = Banco(saldo_inicial)
hilos = []

print(f"Saldo inicial: ${saldo_inicial}")

# Crear hilos para cada cliente
for i in range(num_clientes):
    hilo = threading.Thread(target=cliente, args=(banco, i, retiros_por_cliente))
    hilos.append(hilo)
    hilo.start()

# Esperar a que todos terminen
for hilo in hilos:
    hilo.join()

# Cálculo del saldo teórico esperado (promedio de retiro: 125)
retiros_totales = num_clientes * retiros_por_cliente
saldo_teorico = saldo_inicial - (retiros_totales * 125)

print(f"\nSaldo final: ${banco.saldo}")
print(f"Saldo teórico esperado: ${saldo_teorico}")
print(f"Total de retiros realizados: {retiros_totales}")