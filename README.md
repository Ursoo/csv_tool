# CSV to PostgreSQL tool

A Python practice project that will validate a messy CSV file against a PostgreSQL table and load it.

## Current status

Work in progress.

- [x] Read the CSV into a list of dicts (one per row)
- [x] Fetch column metadata from `information_schema`
- [ ] Take the table name and CSV path as arguments
- [ ] Validate rows
- [ ] Insert rows into the database

## Requirements

- Python 3.7+
- PostgreSQL (tested in a Docker container)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_user
DB_PASSWORD=your_password
```

Create the target table:

```sql
CREATE TABLE orders (
    customer   varchar(160) NOT NULL,
    quantity   integer      NOT NULL CHECK (quantity > 0),
    unit_price numeric(6,2) NOT NULL CHECK (unit_price > 0),
    order_date date         NOT NULL,
    city       varchar(168),
    UNIQUE (customer, order_date, quantity, unit_price)
);
```

## Usage

Put the input file at `./source_file.csv`, then run from the project root:

```bash
python3 main.py
```

For now the script prints the metadata of the `orders` table. Both the file path and the table name are hardcoded.