#!/usr/bin/env python3
"""scrap – hämta en webbsida som text via scrapling.

  scrap URL            billig hämtning först, stealth-Chromium om sidan är tom/blockerad
  scrap --stealth URL  direkt till stealth (JS-sidor, Cloudflare)
  scrap --css SEL URL  skriv bara texten i noderna som matchar SEL

Kräver scrapling, se references/scrapling.md.
"""
import argparse
import sys

from scrapling.fetchers import Fetcher, StealthyFetcher

ap = argparse.ArgumentParser()
ap.add_argument("url")
ap.add_argument("--stealth", action="store_true")
ap.add_argument("--css")
ap.add_argument("--max", type=int, default=20000, help="max tecken ut")
a = ap.parse_args()


def text(page):
    if a.css:
        return "\n---\n".join(n.get_all_text(strip=True) for n in page.css(a.css))
    return page.get_all_text(strip=True)


page, how = None, "plain"
if not a.stealth:
    try:
        page = Fetcher.get(a.url, timeout=30)
        if page.status != 200 or len(text(page)) < 200:
            page = None
    except Exception as exc:
        print(f"[plain misslyckades: {exc}]", file=sys.stderr)
if page is None:
    how = "stealth"
    page = StealthyFetcher.fetch(a.url, headless=True, network_idle=True, timeout=90000)

ut = text(page)
print(f"[{how}, status {page.status}, {len(ut)} tecken] {page.url}", file=sys.stderr)
if len(ut) < 200:
    sys.exit("FEL: sidan gav nästan ingen text (inloggningsvägg, blockering eller tom sida).")
print(ut[: a.max])
