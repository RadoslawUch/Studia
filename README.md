# Integracja jednokierunkowa (JSON -> PostgreSQL)

Skrypt import_orders.py odczytuje zamówienia z pliku data/orders.json i zapisuje je do tabeli imported_orders w PostgreSQL.

## Uruchomienie
1. Ustaw zmienne w pliku .env (DATABASE_URL, SOURCE_FILE).
2. Uruchom skrypt: py import_orders.py.
