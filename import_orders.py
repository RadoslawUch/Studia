import json
import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import psycopg


def main() -> int:
    load_dotenv()

    database_url = os.getenv("DATABASE_URL")
    source_file = os.getenv("SOURCE_FILE", "data/orders.json")

    if not database_url:
        print("Błąd: brak zmiennej DATABASE_URL w pliku .env.", file=sys.stderr)
        return 1

    path = Path(source_file)
    try:
        raw_text = path.read_text(encoding="utf-8")
        orders = json.loads(raw_text)
    except FileNotFoundError:
        print(f"Błąd: nie znaleziono pliku źródłowego '{path}'.", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"Błąd: niepoprawny format JSON w pliku '{path}': {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Błąd odczytu pliku '{path}': {exc}", file=sys.stderr)
        return 1

    if not isinstance(orders, list):
        print("Błąd: plik JSON powinien zawierać listę rekordów.", file=sys.stderr)
        return 1

    sql = """
    INSERT INTO imported_orders (order_id, customer_email, amount, currency)
    VALUES (%(order_id)s, %(customer_email)s, %(amount)s, %(currency)s)
    ON CONFLICT (order_id) DO UPDATE SET
        customer_email = EXCLUDED.customer_email,
        amount = EXCLUDED.amount,
        currency = EXCLUDED.currency;
    """

    try:
        with psycopg.connect(database_url) as conn:
            with conn.cursor() as cur:
                for order in orders:
                    cur.execute(sql, order)
            conn.commit()
    except KeyError as exc:
        print(f"Błąd: w rekordzie JSON brakuje wymaganego pola {exc}.", file=sys.stderr)
        return 1
    except psycopg.Error as exc:
        print(f"Błąd bazy danych PostgreSQL: {exc}", file=sys.stderr)
        return 1

    print(f"Sukces! Zapisano lub zaktualizowano rekordów: {len(orders)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())