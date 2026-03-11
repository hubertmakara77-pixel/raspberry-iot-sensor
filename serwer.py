from flask import Flask
import board
import adafruit_dht
import time

app = Flask(__name__)
dhtDevice = adafruit_dht.DHT11(board.D4)

# Zmienne globalne zapamietujace ostatni udany pomiar
ostatnia_temp = "--"
ostatnia_wilg = "--"

@app.route('/')
def strona_glowna():
    global ostatnia_temp, ostatnia_wilg
    
    # Skrypt sprobuje odczytac dane z czujnika do 3 razy w tle
    for _ in range(3):
        try:
            t = dhtDevice.temperature
            w = dhtDevice.humidity
            if t is not None and w is not None:
                ostatnia_temp = t
                ostatnia_wilg = w
                break # Udalo sie, przerywamy petle!
        except RuntimeError:
            time.sleep(0.5) # Blad czujnika, czekamy pol sekundy i probujemy jeszcze raz
            continue
        except Exception as error:
            dhtDevice.exit()
            raise error

    # Generujemy strone HTML. Jesli pomiar wciaz sie nie udaje, 
    # wyswietli sie po prostu 'ostatnia_temp', a strona i tak odswiezy sie za 5 sekund!
    html = f"""
    <html>
        <head>
            <title>Stacja IoT Raspberry Pi</title>
            <meta http-equiv="refresh" content="5">
            <style>
                body {{ font-family: Arial, sans-serif; background-color: #f4f4f9; text-align: center; margin-top: 50px; }}
                .karta {{ background: white; padding: 30px; border-radius: 10px; box-shadow: 0px 4px 10px rgba(0,0.0,0.1); display: inline-block; }}
                h1 {{ color: #333; }}
                .wartosc {{ font-size: 40px; font-weight: bold; color: #007BFF; }}
            </style>
        </head>
        <body>
            <div class="karta">
                <h1>Sensor Serwerowni (Raspberry Pi)</h1>
                <p>Temperatura:</p>
                <p class="wartosc">{ostatnia_temp} &deg;C</p>
                <p>Wilgotnosc:</p>
                <p class="wartosc">{ostatnia_wilg} %</p>
                <p style="color: gray; font-size: 12px;">Strona odswieza sie automatycznie co 5 sekund.</p>
            </div>
        </body>
    </html>
    """
    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
