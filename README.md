# Integracja jednokierunkowa (JSON -> PostgreSQL)

Skrypt `import_orders.py` odczytuje zamówienia z pliku `data/orders.json` i zapisuje je do tabeli `imported_orders` w PostgreSQL.

## Uruchomienie

1. Zainstaluj wymagane biblioteki z pliku `requirements.txt`:
   ```bash
   pip install -r requirements.txt