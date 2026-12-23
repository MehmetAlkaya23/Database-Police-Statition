# Police Station Records Database

An early Python project: a small records system for a police station, stored in SQLite. Each kind of record has its own table and its own Python class with methods to add a record and look one up by its key.

| Record | File | Database | Key |
| --- | --- | --- | --- |
| Officers | `officers.py` | `police.db` | badge number |
| Police vehicles | `vehichles.py` | `police_cars.db` | plate number |
| Weapons | `guns.py` | `guns.db` | serial number |

All names, plates and serial numbers in the files are sample data.

## Tech

Python 3 and the built-in `sqlite3` module. No other packages are needed.

## Run it

The scripts insert sample rows but don't create the tables, so create them first, for example by running this once in Python:

```python
import sqlite3

tables = {
    "police.db": "CREATE TABLE officers (badge_number INTEGER PRIMARY KEY, first_name TEXT, last_name TEXT, age INTEGER)",
    "police_cars.db": "CREATE TABLE police_cars (plate_number TEXT PRIMARY KEY, brand TEXT, model TEXT, year INTEGER)",
    "guns.db": "CREATE TABLE guns (serial_number TEXT PRIMARY KEY, brand TEXT, model TEXT, caliber TEXT)",
}
for db, sql in tables.items():
    with sqlite3.connect(db) as conn:
        conn.execute(sql)
```

Then run a script, for example:

```sh
python3 vehichles.py
```

## What I'd improve next

- Create the tables from Python so each script runs on a fresh machine.
- Use `?` placeholders in `officers.py`, as the other two files already do, and look officers up by badge number.
- Keep all three tables in one database file and add a small command-line menu.
