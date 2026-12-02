#!/usr/bin/env python3
"""Bouwt het CoS Dashboard uit src.html en de iconen.

Gebruik (vanuit de hoofdmap van de repo):
  python3 relax-dashboard/build.py            schrijft het gebouwde bestand in de skill
  python3 relax-dashboard/build.py --check    controleert of het gebouwde bestand gelijk is aan de bron

Het gebouwde bestand staat in plugins/chief-of-staff-pro/skills/dashboard/assets/cos-dashboard.html.
Pas nooit het gebouwde bestand aan, alleen src.html, en bouw daarna opnieuw.
"""
import json
import pathlib
import sys

HIER = pathlib.Path(__file__).resolve().parent
DOEL = HIER.parent / "plugins" / "chief-of-staff-pro" / "skills" / "dashboard" / "assets" / "cos-dashboard.html"


def bouw():
    h = (HIER / "src.html").read_text(encoding="utf8")
    iconen = json.loads((HIER / "ruimte-iconen.json").read_text(encoding="utf8"))
    vervang = {
        "__RUIMTE_ICONEN__": json.dumps(iconen).replace("</", "<\\/"),
        "__BEELDMERK__": (HIER / "beeldmerk176.b64").read_text(encoding="utf8").strip(),
        "__FAVICON__": (HIER / "favicon.b64").read_text(encoding="utf8").strip(),
        "__ICOON__": (HIER / "icoon256.b64").read_text(encoding="utf8").strip(),
    }
    for sleutel, waarde in vervang.items():
        h = h.replace(sleutel, waarde)
    if any(k in h for k in vervang):
        sys.exit("Een plekhouder is niet vervangen.")
    return h


def main():
    h = bouw()
    if "--check" in sys.argv:
        if not DOEL.exists() or DOEL.read_text(encoding="utf8") != h:
            print("Het gebouwde dashboard loopt niet gelijk met src.html. Draai: python3 relax-dashboard/build.py")
            return 1
        print("Dashboard gelijk met de bron.")
        return 0
    DOEL.parent.mkdir(parents=True, exist_ok=True)
    DOEL.write_text(h, encoding="utf8")
    print(f"Gebouwd: {DOEL.relative_to(HIER.parent)} ({len(h.encode('utf8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
