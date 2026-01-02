
![map](https://github.com/user-attachments/assets/301e4e35-e80f-4d50-81a6-08d5ae8e33b4)

# Flight Analytics – Data Engineering Portfolio Project

## Project Overview

**Flight Analytics** is an end-to-end data engineering and analytics project built with **Python** and **PostgreSQL**, using a realistic aviation dataset containing flights, routes, airports, tickets, and fares.

The goal of this project is to demonstrate practical skills required for a **Junior Data Engineer / Analytics Engineer** role:

* Data extraction from relational databases
* Data transformation and aggregation
* Metrics calculation
* Data visualization
* Project structure, logging, and reproducibility

This project is designed explicitly as a **portfolio project for recruiters**.

---

## Tech Stack

* **Python 3.11**
* **PostgreSQL** (aviation dataset)
* **SQLAlchemy** – database connectivity
* **Pandas** – data transformation
* **Matplotlib** – static visualizations
* **Folium** – interactive maps
* **Logging** – pipeline observability
* **VS Code** – development environment

---

## Project Structure

```
flight-analytics-postgresql-python/
├── src/
│   ├── main.py          # Pipeline entry point
│   ├── extract.py       # SQL extraction logic
│   ├── transform.py     # Data cleaning & feature engineering
│   ├── visualize.py     # Charts & maps
│   └── config.py        # DB & app configuration
│
├── outfile/
│   ├── flight_routes_map.html
│   └── ticket_price_vs_volume.png
│
├── requirements.txt
└── README.md
```

---

## Data Pipeline (ETL)

### Extract

* Connects to PostgreSQL using SQLAlchemy
* Reads data from tables and views such as:

  * `routes`
  * `flights`
  * `tickets`
  * `ticket_flights`
  * `airports_data`

### Transform

* Cleans and prepares data using Pandas
* Feature engineering examples:

  * Route-level aggregation
  * Average ticket price per fare class
  * Ticket volume per fare condition
  * Parsing geographic coordinates

### Load / Output

* Generates **visual outputs** instead of loading to another DB:

  * Interactive route map (HTML)
  * Business metrics charts (PNG)

---

## Visualizations

### Interactive Flight Routes Map

* Displays flight routes between airports
* Airports plotted using real geographic coordinates
* Hover tooltips show:

  * Route
  * Flight duration
  * Days of operation

**Output:** `outfile/flight_routes_map.html`

### Ticket Volume vs Average Price

* Dual-axis chart:

  * Bar chart → number of tickets
  * Line chart → average ticket price
* Grouped by fare condition (Economy, Comfort, Business)

**Output:** `outfile/ticket_price_vs_volume.png`

---

## Example Business Metrics

| Fare Condition | Avg Price | Ticket Count |
| -------------- | --------: | -----------: |
| Economy        |    16,005 |    2,078,977 |
| Comfort        |    32,722 |       39,154 |
| Business       |    51,394 |      242,204 |

These metrics simulate real airline revenue analysis use cases.

---

## Engineering Best Practices

* Modular code (extract / transform / visualize)
* Reproducible paths using `pathlib`
* Logging for pipeline steps
* Clear separation of concerns
* Readable and maintainable code style

---

## Why This Project Matters

This project mirrors real-world data engineering work:

* Working with **large relational datasets**
* Combining **SQL + Python** effectively
* Creating **business-facing analytics outputs**
* Writing code that is production-ready, not notebook-only

It is intentionally built without heavy frameworks (Spark, Airflow) to focus on **fundamentals done well**.

---

## Future Improvements

* Add unit tests (pytest)
* Introduce dbt models for transformations
* Orchestrate with Airflow or Prefect
* Export metrics to a BI tool
* Containerize with Docker

---

⭐ If you are a recruiter or hiring manager, feel free to explore the code and visual outputs — this project reflects how I approach real data problems.
