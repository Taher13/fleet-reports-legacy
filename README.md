# fleet-reports-legacy

> **Fictional service.** This repository is part of a security remediation demo. The company, vehicles, VINs (WMI `ZZZ`), people and secrets in it are all synthetic.

Legacy Flask app that produces fleet reports (utilisation by region, charging summary) as JSON or CSV, and serves nightly vehicle report logs.

Owner: unknown. Python 3.11, Flask, in-memory SQLite. There are no automated tests.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/healthz` | Liveness |
| GET | `/reports` | Available reports |
| GET | `/reports/fleet-utilization?region=&format=csv` | Vehicles and kilometres per region and model |
| GET | `/reports/charging-summary?format=csv` | Energy delivered per vehicle, AC vs DC |
| GET | `/vehicles/<vin>` | One vehicle |
| GET | `/v1/vehicles/<vin>/logs` | Report log files for a vehicle |
| GET | `/v1/vehicles/<vin>/logs/<name>` | Download one report log |

## Development

```sh
make run      # serves on :8086 (LOG_DIR override); needs python3.11
make test
make lint
make docker
make sec-evidence   # security fix evidence, see security-remediation
```

```sh
curl http://localhost:8086/v1/vehicles/ZZZEV1A27RA000101/logs/tpms.log
```
