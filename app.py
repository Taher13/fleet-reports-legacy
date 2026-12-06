import csv
import io
import os

from flask import Flask, abort, jsonify, request, send_file

from reports.data import connect

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.environ.get("LOG_DIR", os.path.join(BASE_DIR, "var", "logs"))

app = Flask(__name__)
db = connect()

REPORTS = {
    "fleet-utilization": "Odometer and model mix per region",
    "charging-summary": "Energy delivered per vehicle, AC vs DC",
}


def respond(rows, name):
    if request.args.get("format") == "csv":
        buf = io.StringIO()
        if rows:
            writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        return (
            buf.getvalue(),
            200,
            {
                "Content-Type": "text/csv",
                "Content-Disposition": f'attachment; filename="{name}.csv"',
            },
        )
    return jsonify({"report": name, "rows": rows})


@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok"})


@app.get("/reports")
def list_reports():
    return jsonify({"reports": [{"name": k, "description": v} for k, v in REPORTS.items()]})


@app.get("/reports/fleet-utilization")
def fleet_utilization():
    region = request.args.get("region")
    sql = "SELECT region, model, COUNT(*) AS vehicles, SUM(odometer_km) AS total_km FROM vehicles"
    params = []
    if region:
        sql += " WHERE region = ?"
        params.append(region)
    sql += " GROUP BY region, model ORDER BY region, model"
    rows = [dict(r) for r in db.execute(sql, params)]
    return respond(rows, "fleet-utilization")


@app.get("/reports/charging-summary")
def charging_summary():
    rows = [
        dict(r)
        for r in db.execute(
            "SELECT vin, kind, COUNT(*) AS sessions, ROUND(SUM(kwh), 1) AS kwh "
            "FROM charging GROUP BY vin, kind ORDER BY vin, kind"
        )
    ]
    return respond(rows, "charging-summary")


@app.get("/vehicles/<vin>")
def vehicle(vin):
    row = db.execute("SELECT * FROM vehicles WHERE vin = ?", (vin,)).fetchone()
    if row is None:
        abort(404)
    return jsonify(dict(row))


@app.get("/v1/vehicles/<vin>/logs")
def list_logs(vin):
    folder = os.path.join(LOG_DIR, vin)
    logs = (
        sorted(f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f)))
        if os.path.isdir(folder)
        else []
    )
    return jsonify({"vin": vin, "logs": logs})


@app.get("/v1/vehicles/<vin>/logs/<path:name>")
def get_log(vin, name):
    try:
        return send_file(LOG_DIR + "/" + vin + "/" + name, mimetype="text/plain", as_attachment=True)
    except FileNotFoundError:
        abort(404)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8086")))
