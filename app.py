#!/usr/bin/env python3
"""
osint_breach_check/app.py
-------------------------
Web app yar oo localhost-ku shaqeynaya oo ku baadhi kara email/phone/username
xog la breach lagu sameeyey (HIBP + DeHashed).
"""

import csv
import io
import json
import os

from flask import Flask, render_template, request, Response, redirect, url_for

from check_breach import BreachChecker


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-me-in-production")

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "config.json")


def load_config():
    """Akhri config.json haddii uu jiro. Haddii kale dib u soo celi dict empty."""
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as exc:
            print(f"[WARN] config.json akhriska wuu fashilmay: {exc}")
    return {}


config = load_config()
checker = BreachChecker(
    hibp_key=config.get("HIBP_API_KEY"),
    dehashed_email=config.get("DEHASHED_EMAIL"),
    dehashed_key=config.get("DEHASHED_API_KEY"),
)

# Natiijooyinka ugu dambeeyay (waxaa loo isticmaalaa export).
latest_results = {"results": []}


def generate_csv(results):
    """Soo abuur CSV string ka dibba natiijooyinka."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        "target",
        "source",
        "breach_name",
        "domain",
        "breach_date",
        "data_classes",
        "extra_info",
    ])

    for item in results:
        target = item.get("target", "")

        # --- HIBP ---
        hibp = item.get("hibp") or {}
        if hibp.get("error"):
            writer.writerow([target, "hibp", "ERROR", "", "", "", hibp["error"]])
        elif hibp.get("found"):
            for breach in hibp.get("breaches", []):
                writer.writerow([
                    target,
                    "hibp",
                    breach.get("Name", ""),
                    breach.get("Domain", ""),
                    breach.get("BreachDate", ""),
                    "; ".join(breach.get("DataClasses", [])),
                    f"verified={breach.get('IsVerified')}; pwn_count={breach.get('PwnCount')}",
                ])
        else:
            writer.writerow([target, "hibp", "NO_BREACH", "", "", "", "Not found in HIBP"])

        # --- DeHashed ---
        dehashed = item.get("dehashed")
        if dehashed is None:
            continue
        if dehashed.get("error"):
            writer.writerow([target, "dehashed", "ERROR", "", "", "", dehashed["error"]])
            continue
        if not dehashed.get("found"):
            writer.writerow([target, "dehashed", "NO_BREACH", "", "", "", "Not found in DeHashed"])
            continue
        for entry in dehashed.get("entries", []):
            extra_parts = []
            for key in ["email", "username", "phone", "name", "address", "ip_address"]:
                val = entry.get(key)
                if val:
                    extra_parts.append(f"{key}={val}")
            # Password-ka ha ku soo qorin CSV si automatic ah; user wuxuu u baahan yahay inuu soo saaro haddii la doorto.
            has_pass = bool(entry.get("password"))
            if has_pass:
                extra_parts.append("password_present=true")
            writer.writerow([
                target,
                "dehashed",
                entry.get("database_name", ""),
                "",
                "",
                "",
                "; ".join(extra_parts),
            ])

    return output.getvalue()


def generate_json(results):
    return json.dumps({"results": results}, indent=2, ensure_ascii=False)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        raw = request.form.get("targets", "")
        targets = [line.strip() for line in raw.splitlines() if line.strip()]

        if not targets:
            return render_template("index.html", error="Fadlan geli ugu yaraan hal email/phone/username.")

        include_dehashed = bool(request.form.get("include_dehashed"))

        # Caveat: phone numbers with '+' may need URL encoding? Requests handles it.
        results = []
        for target in targets:
            result = checker.check_target(target, include_dehashed=include_dehashed)
            results.append(result)

        latest_results["results"] = results
        return render_template("results.html", results=results)

    return render_template("index.html", error=None)


@app.route("/export/csv")
def export_csv():
    results = latest_results.get("results", [])
    if not results:
        return redirect(url_for("index"))

    csv_text = generate_csv(results)
    return Response(
        csv_text,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=breach_report.csv"},
    )


@app.route("/export/json")
def export_json():
    results = latest_results.get("results", [])
    if not results:
        return redirect(url_for("index"))

    json_text = generate_json(results)
    return Response(
        json_text,
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=breach_report.json"},
    )


if __name__ == "__main__":
    print("=" * 60)
    print("OSINT Breach Checker")
    print("Fadlan hubi in config.json uu hagaagsan yahay.")
    print("Bogga web-ka: http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host="127.0.0.1", port=5000, debug=True)
