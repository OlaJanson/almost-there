# Scrapling: hämta sidor som blockerar vanlig hämtning

Fungerar bara i Claude Code, eftersom Python körs på användarens dator. I claude.ai finns inte möjligheten. Be då användaren spara sidan som PDF.

## Installera (en gång)

Fråga användaren innan du installerar något.

Kontrollera först om uv finns: `command -v uv || ls ~/.local/bin/uv`. Saknas det:
`curl -LsSf https://astral.sh/uv/install.sh | sh` (inget administratörslösenord krävs). uv hämtar själv rätt Python.

```bash
uv run --python 3.12 --with "scrapling[fetchers]" scrapling install
```

Det steget laddar ner en webbläsare och tar några minuter.

## Använda

```bash
SKILL="<skillens mapp, visas när skillen laddas>"
uv run --python 3.12 --with "scrapling[fetchers]" python "$SKILL/scripts/scrap.py" "https://exempel.se/sida"
uv run --python 3.12 --with "scrapling[fetchers]" python "$SKILL/scripts/scrap.py" --stealth "https://exempel.se/sida"
uv run --python 3.12 --with "scrapling[fetchers]" python "$SKILL/scripts/scrap.py" --css "article" "https://exempel.se/sida"
``` Skriptet provar först en vanlig hämtning. Om sidan är tom eller blockerad öppnar det en dold webbläsare, vilket fungerar för sidor som kräver JavaScript.

## Gränser

- Hämta bara offentliga sidor. Logga aldrig in, och försök inte ta dig förbi inloggningsväggar. Det gäller till exempel LinkedIn-profiler och stängda grupper.
- Hämta en sida i taget, med några sekunders mellanrum. Skrapa aldrig hela webbplatser.
- Om skriptet säger att sidan gav nästan ingen text är det oftast en inloggningsvägg. Be användaren om en PDF eller en kopia av texten.
