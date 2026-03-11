import time
import board
import adafruit_dht

# Inicjalizacja czujnika DHT11 podłączonego do pinu GPIO 4 (D4)
dhtDevice = adafruit_dht.DHT11(board.D4)

print("Inicjalizacja czujnika... Pobieram dane (to moze potrwac 2-3 sekundy).")

try:
    # Pobieramy fizyczne wartosci z pinu
    temperatura = dhtDevice.temperature
    wilgotnosc = dhtDevice.humidity
    
    # Wyswietlamy wynik na ekranie
    print(f"SUKCES! Temperatura wynosi: {temperatura} C, a wilgotnosc: {wilgotnosc} %")

except RuntimeError as error:
    # Czujniki DHT czasem "guba" impulsy elektryczne. To normalne.
    print(f"Maly blad odczytu (typowe dla DHT11): {error.args[0]}")
except Exception as error:
    dhtDevice.exit()
    raise error

dhtDevice.exit()
