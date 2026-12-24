# Store Inventory

ESOF401 final project

Author: Osama Almamari

A small store API. Users can see the products and buy them, and the stock goes down after each purchase.

## Endpoints

| Method | Path | What it does |
|---|---|---|
| GET | /products | Shows all products and their stock |
| POST | /buy | Buys a product and reduces its stock |
| GET | /health | Shows that the app is running |
| GET | /metrics | Gives the numbers to Prometheus |

`/buy` returns 400 for a quantity below 1, 404 for an unknown product and 409 when there is not enough stock.

## Tools

- **Docker:** packs the app with everything it needs, so it runs the same on any computer.
- **GitHub Actions:** builds, tests and packages the app after every push.
- **Prometheus and Grafana:** show how many requests the store gets, how many fail and how fast it answers.

## How to run

You need Git and Docker Desktop. Start Docker Desktop first.

```
git clone https://github.com/Osama-almamari9/store-inventory.git
cd store-inventory
docker compose up --build -d
```

| Service | Address | Login |
|---|---|---|
| API docs | http://127.0.0.1:8000/docs | none |
| Prometheus | http://127.0.0.1:9090/targets | none |
| Grafana | http://127.0.0.1:3000 | admin / admin (local default) |

In Grafana, open **Dashboards** and choose **Store Inventory - Osama Almamari**. Use `/buy` in the API docs a few times to see the charts move.

To stop everything:

```
docker compose down
```

## How to test

You need Python 3.12.

```
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

## Note

Stock is kept in memory, so it resets when the app restarts. Both GitHub accounts in the commit history (Osama-almamari9 and OsamaAlmamari) belong to me.