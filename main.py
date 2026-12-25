import time
from detector import Detector

def main():
    detector = Detector()
    print("Iniciando sistema de señales a 5 segundos...")

    # Simulación de precios cada 5 segundos (reemplaza por tu API)
    simulated_prices = [100.0, 100.1, 99.9, 100.2]

    for price in simulated_prices:
        signal = detector.get_signal(price)
        print(f"Precio: {price} | Señal: {signal}")
        time.sleep(1)

if __name__ == "__main__":
    main()
