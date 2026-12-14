# Scrapling: hämta sidor som blockerar vanlig hämtning

Fungerar bara i Claude Code, eftersom Python körs på användarens dator. I claude.ai finns inte möjligheten. Be då användaren spara sidan som PDF.

## Installera (en gång)

Fråga användaren innan du installerar något.

```bash
python3 -m venv ~/scrapling-venv
~/scrapling-venv/bin/pip install "scrapling[fetchers]"
~/scrapling-venv/bin/scrapling install
```

Det sista steget laddar ner en webbläsare och tar några minuter.

## Använda

```bash
~/scrapling-venv/bin/python scripts/scrap.py "https://exempel.se/sida"
~/scrapling-venv/bin/python scripts/scrap.py --stealth "https://exempel.se/sida"
~/scrapling-venv/bin/python scripts/scrap.py --css "article" "https://exempel.se/sida"
```

Sökvägen `scripts/scrap.py` är relativ till skillens mapp. Skriptet provar först en vanlig hämtning. Om sidan är tom eller blockerad öppnar det en dold webbläsare, vilket fungerar för sidor som kräver JavaScript.

## Gränser

- Hämta bara offentliga sidor. Logga aldrig in, och försök inte ta dig förbi inloggningsväggar. Det gäller till exempel LinkedIn-profiler och stängda grupper.
- Hämta en sida i taget, med några sekunders mellanrum. Skrapa aldrig hela webbplatser.
- Om skriptet säger att sidan gav nästan ingen text är det oftast en inloggningsvägg. Be användaren om en PDF eller en kopia av texten.
