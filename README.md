# 🌡️ Stacja Środowiskowa IoT (Raspberry Pi + DHT11 + PRTG)

Profesjonalny system monitorowania temperatury i wilgotności oparty na mikrokontrolerze Raspberry Pi. Projekt integruje fizyczny odczyt z czujników z nowoczesnym interfejsem webowym (Flask) oraz korporacyjnym systemem monitoringu sieci PRTG Network Monitor (protokół SNMP).

## 🛠️ Architektura Sprzętowa
* **Jednostka centralna:** Raspberry Pi (OS Lite)
* **Czujnik:** DHT11 (Temperatura i Wilgotność)
* **Podłączenie:** Pin sygnałowy czujnika podpięty pod **GPIO 4** (Pin 7 na płytce).

## 💻 Struktura Projektu
Projekt składa się z trzech głównych modułów:
1. `czujnik.py` - Skrypt diagnostyczny do testowania fizycznego połączenia z czujnikiem DHT11.
2. `serwer.py` - Lekki serwer webowy oparty na frameworku **Flask**, wyświetlający aktualne odczyty na odświeżającej się stronie HTML.
3. `snmp_temp.py` - Zoptymalizowany skrypt agenta odpytywany w tle przez demona `snmpd`. Zawiera pętlę prób (retry loop) niwelującą błędy odczytu impulsów z pinu GPIO.

## ⚙️ Wymagania i Instalacja
Aby uruchomić projekt, system wymaga zainstalowania bibliotek systemowych oraz wirtualnego środowiska Pythona:

sudo apt update
sudo apt install python3-libgpiod python3-venv python3-dev build-essential snmpd -y
python3 -m venv snmp_env --system-site-packages
source snmp_env/bin/activate
pip install adafruit-circuitpython-dht Flask


## 🚀 Uruchomienie Serwera Web
Aby uruchomić podgląd na żywo przez przeglądarkę (dostępny w sieci lokalnej pod portem 5000):

python serwer.py


## 📡 Integracja z systemem PRTG (SNMP)
Skrypt `snmp_temp.py` jest zintegrowany z systemem Linux za pomocą dyrektywy `extend` w pliku `/etc/snmp/snmpd.conf`.
Agent SNMP uruchamia skrypt w przestrzeni `/tmp`, omijając restrykcje uprawnień katalogów domowych, a następnie zwraca czystą wartość liczbową bezpośrednio do systemu PRTG Network Monitor w celu generowania wykresów i powiadomień alarmowych.

---

# 🇬🇧 English Version

# 🌡️ IoT Environmental Station (Raspberry Pi + DHT11 + PRTG)

A professional temperature and humidity monitoring system based on the Raspberry Pi microcontroller. The project integrates physical sensor readings with a modern web interface (Flask) and an enterprise network monitoring system, PRTG Network Monitor (via SNMP protocol).

## 🛠️ Hardware Architecture
* **Central Unit:** Raspberry Pi (OS Lite)
* **Sensor:** DHT11 (Temperature & Humidity)
* **Connection:** Sensor data pin connected to **GPIO 4** (Physical Pin 7 on the board).

## 💻 Project Structure
The project consists of three main modules:
1. `czujnik.py` - Diagnostic script for testing the physical connection with the DHT11 sensor.
2. `serwer.py` - A lightweight web server based on the **Flask** framework, displaying live readings on an auto-refreshing HTML page.
3. `snmp_temp.py` - An optimized agent script polled in the background by the `snmpd` daemon. It includes a retry loop to mitigate GPIO pulse reading errors.

## ⚙️ Requirements and Installation
To run the project, the system requires installing system libraries and a Python virtual environment:

sudo apt update
sudo apt install python3-libgpiod python3-venv python3-dev build-essential snmpd -y
python3 -m venv snmp_env --system-site-packages
source snmp_env/bin/activate
pip install adafruit-circuitpython-dht Flask


## 🚀 Running the Web Server
To launch the live preview via browser (available on the local network at port 5000):

python serwer.py


## 📡 Integration with PRTG Network Monitor (SNMP)
The `snmp_temp.py` script is integrated with the Linux system using the `extend` directive in the `/etc/snmp/snmpd.conf` file.
The SNMP agent runs the script in the `/tmp` directory, bypassing home directory permission restrictions, and then returns a clean numerical value directly to PRTG Network Monitor for generating graphs and triggering alarms.
