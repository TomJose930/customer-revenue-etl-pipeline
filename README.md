# Customer Revenue ETL Pipeline

## Overview
This project demonstrates a simple ETL pipeline built with Python and SQL.

The pipeline:
- extracts raw customer revenue data from a CSV file
- transforms and cleans the data
- loads the processed data into a SQLite database

## Tech Stack
- Python
- Pandas
- SQL
- SQLite
- Git & GitHub

## Project Structure
- `data/raw/` → raw input data
- `data/processed/` → cleaned output data
- `scripts/` → ETL scripts
- `sql/` → schema

## Pipeline Steps
1. Extract raw customer transaction data
2. Clean and transform the dataset
3. Aggregate customer revenue by region
4. Load the final data into SQLite

## How to Run

```bash
python scripts/extract.py
python scripts/transform.py
python scripts/load.py