import json
import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg


def load_orders(file_path: Path) -> list[dict]:
    if not file_path.exists():
        raise FileNotFoundError(f"Brak pliku z danymi: {file_path}")

    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, list):
        raise ValueError("Plik JSON musi zawierać listę obiektów zamówień.")

    return data


def upsert_orders(database_url: str, orders: list[dict]) -> int:
    sql = """
    INSERT INTO imported_orders (order_id, customer_email, amount, currency)
    VALUES (%(order_id)s, %(customer_email)s, %(amount)s, %(currency)s)
    ON CONFLICT (order_id) DO UPDATE SET
        customer_email = EXCLUDED.customer_email,
        amount = EXCLUDED.amount,
        currency = EXCLUDED.currency,
        imported_at = CURRENT_TIMESTAMP;
    """

    required_keys = {"order_id", "customer_email", "amount", "currency"}

    with psycopg.connect(database_url) as conn:
        with conn.cursor() as cur:
            for item in orders:
                missing = required_keys - set(item.keys())
                if missing:
                    raise ValueError(f"Brak wymaganych pól w rekordzie: {missing}")
                cur.execute(sql, item)
        conn.commit()

    return len(orders)


def main() -> None:
    load_dotenv()

    database_url = os.getenv("DATABASE_URL")
    source_file = Path(os.getenv("SOURCE_FILE", "data/orders.json"))

    if not database_url:
        raise RuntimeError("Brak zmiennej DATABASE_URL w pliku .env")

    orders = load_orders(source_file)
    count = upsert_orders(database_url, orders)
    print(f"Sukces! Zapisano lub zaktualizowano rekordów: {count}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Błąd importu: {exc}")
        raise SystemExit(1)