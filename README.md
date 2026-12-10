# Integracja jednokierunkowa (JSON -> PostgreSQL)

Skrypt `import_orders.py` odczytuje zamówienia z pliku `data/orders.json` i zapisuje je do tabeli `imported_orders` w bazie PostgreSQL. Przy ponownym uruchomieniu istniejące rekordy są aktualizowane na podstawie `order_id`.

## Wymagania

* Python 3.10+
* Uruchomiony serwer PostgreSQL

## Struktura projektu

* `import_orders.py` – główny skrypt realizujący odczyt pliku JSON i zapis do bazy danych
* `data/orders.json` – przykładowy plik wejściowy z zamówieniami
* `.env.example` – wzór pliku konfiguracyjnego ze zmiennymi środowiskowymi
* `requirements.txt` – lista wymaganych bibliotek (`psycopg`, `python-dotenv`)

## Uruchomienie krok po kroku

1. Pobierz repozytorium i przejdź do folderu projektu:

    git clone https://github.com/RadoslawUch/Studia.git
    cd Studia

2. Zainstaluj wymagane biblioteki:

    pip install -r requirements.txt

3. Utwórz plik `.env` na podstawie `.env.example` i wpisz w nim swoje dane połączenia do bazy oraz ścieżkę do pliku JSON:

    DATABASE_URL=postgresql://uzytkownik:haslo@localhost:5432/nazwa_bazy
    SOURCE_FILE=data/orders.json

4. Utwórz w swojej bazie PostgreSQL tabelę `imported_orders` (jeśli jeszcze nie istnieje). Kolumna `order_id` musi być unikalna (`PRIMARY KEY` lub `UNIQUE`), aby działała aktualizacja istniejących zamówień:

    CREATE TABLE imported_orders (
        order_id VARCHAR(50) PRIMARY KEY,
        customer_email VARCHAR(255) NOT NULL,
        amount NUMERIC(10, 2) NOT NULL,
        currency VARCHAR(10) NOT NULL
    );

5. Uruchom skrypt importujący:

    py import_orders.py

Na Linuxie lub macOS użyj `python3 import_orders.py`.