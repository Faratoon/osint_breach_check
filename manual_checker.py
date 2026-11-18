#!/usr/bin/env python3
"""
manual_checker.py
-----------------
CLI dashboard yar oo lagu gashado natiijooyinka Have I Been Pwned
ka dibna lagu soo saaro report CSV/JSON.

Sababtoo ah HIBP API uu u baahan yahay key lacag leh, qalabkan wuxuu
kuu ogolaanayaa inaad natiijooyinka ka soo website-ka HIBP gashato
adiga, app-ku waxayna kuu samaynaysaa report nadiif ah.

Soo koobid:
    python manual_checker.py
"""

import csv
import json
import os
from datetime import datetime
from getpass import getpass


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def print_header():
    print("=" * 60)
    print("🛡️  OSINT Manual Breach Checker")
    print("   Halkaadan ku qor natiijooyinka Have I Been Pwned")
    print("   Waxaan kuu sameynaa report CSV + JSON")
    print("=" * 60)
    print()


def get_target_info():
    print(" doorayso nooca xogta aad baadhi doonto:")
    print("1. Email")
    print("2. Phone number")
    print("3. Username")
    choice = input("> ").strip()

    if choice == "1":
        target_type = "email"
        target = input("Geli email-ka: ").strip()
    elif choice == "2":
        target_type = "phone"
        target = input("Geli lambarka (tusaale +252612345678): ").strip()
    elif choice == "3":
        target_type = "username"
        target = input("Geli username-ka: ").strip()
    else:
        print("[XOGTO] Doorasho khaldan. Email-kan loo qaadayaa.")
        target_type = "email"
        target = input("Geli email-ka: ").strip()

    notes = input("Xusuuso/note gaar ah? (banaan dhig haddii aanad rabtin): ").strip()
    return target, target_type, notes


def add_breachs_for_target(target, target_type, notes):
    breaches = []
    print("\nHadda geli natiijooyinka HIBP-ga. Si aad u joojiso, taabo Enter oo kaliya.\n")

    while True:
        name = input("Magaca breach-ka (tusaale: Adobe, LinkedIn): ").strip()
        if not name:
            break

        domain = input("  Domain (tusaale: adobe.com): ").strip()
        breach_date = input("  Breach date (YYYY-MM-DD): ").strip()
        data_classes = input("  Xogtii la qabsaday (comma-separated, tusaale: Email,Password): ").strip()
        pwn_count = input("  Tirada卖la qabsaday (optional): ").strip()

        breaches.append({
            "breach_name": name,
            "domain": domain,
            "breach_date": breach_date,
            "data_classes": data_classes,
            "pwn_count": pwn_count,
        })
        print()

    return {
        "target": target,
        "target_type": target_type,
        "checked_at": datetime.now().isoformat(),
        "notes": notes,
        "breaches": breaches,
    }


def export_csv(records, filename="manual_breach_report.csv"):
    output = []
    output.append([
        "checked_at",
        "target",
        "target_type",
        "breach_name",
        "domain",
        "breach_date",
        "data_classes",
        "pwn_count",
        "notes",
    ])

    for record in records:
        target = record["target"]
        target_type = record["target_type"]
        checked_at = record["checked_at"]
        notes = record["notes"]
        breaches = record["breaches"]

        if not breaches:
            output.append([checked_at, target, target_type, "NO_BREACH", "", "", "", "", notes])
        else:
            for b in breaches:
                output.append([
                    checked_at,
                    target,
                    target_type,
                    b["breach_name"],
                    b["domain"],
                    b["breach_date"],
                    b["data_classes"],
                    b["pwn_count"],
                    notes,
                ])

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(output)

    return filename


def export_json(records, filename="manual_breach_report.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump({"results": records, "generated_at": datetime.now().isoformat()}, f, indent=2, ensure_ascii=False)
    return filename


def main():
    clear_screen()
    print_header()

    records = []
    while True:
        target, target_type, notes = get_target_info()
        record = add_breachs_for_target(target, target_type, notes)
        records.append(record)

        more = input("\nMa rabtaa inaad ku darto mid kale? (h/maya): ").strip().lower()
        if more not in ("h", "haa", "yes", "y"):
            break
        print()

    if records:
        csv_file = export_csv(records)
        json_file = export_json(records)
        print("\n" + "=" * 60)
        print(f"✅ Report la sameeyay:")
        print(f"   CSV : {csv_file}")
        print(f"   JSON: {json_file}")
        print("=" * 60)
    else:
        print("Ma jiro xog la geliyay. Nabad galyo!")


if __name__ == "__main__":
    main()
