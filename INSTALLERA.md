# Installera Almost There-skills

Skriven för Claude Code. Du som är människa: öppna fliken Code i Claude-appen och skriv
"Följ instruktionen på https://github.com/OlaJanson/almost-there/blob/main/INSTALLERA.md".
Claude gör resten och frågar dig när något kräver dig.

## Till Claude

Prata svenska med användaren, korta meddelanden, ett steg i taget.

### 1. Städa bort gamla kopior

Användaren kan ha fått skillsen som zip-filer tidigare. Finns någon av mapparna
`~/.claude/skills/klipp-video` eller `~/.claude/skills/yh-efterfragan`: flytta dem till
`~/.claude/skills-gamla/` (radera inte). Annars finns två skills med samma namn.

### 2. Lägg till marknadsplatsen och installera

```
/plugin marketplace add OlaJanson/almost-there
/plugin install yh-efterfragan@almost-there
/plugin install klipp-video@almost-there
```

Slash-kommandona kan bara användaren skriva. Visa raderna och be hen klistra in dem en i taget.

Misslyckas `marketplace add` med ett behörighetsfel är repot privat och användaren saknar
inloggning: gå till avsnittet *Privat repo* nedan och försök sedan igen.

### 3. Slå på automatisk uppdatering

Be användaren skriva `/plugin`, välja **Marketplaces → almost-there** och slå på
**Enable auto-update**. Då hämtar Claude Code nya versioner när det startar.
Manuellt: `/plugin marketplace update almost-there`.

### 4. Bekräfta

Starta om Claude Code och kontrollera att `/yh-efterfragan` och `/klipp-video` finns.
Säg till användaren vad som installerades och att uppdateringar nu kommer av sig själva.

## Ändra en skill

Alla som är inbjudna till repot får förbättra skillsen. Gör så här när användaren vill ändra något:

1. Första gången: `git clone https://github.com/OlaJanson/almost-there.git ~/almost-there`.
   Annars: `git -C ~/almost-there pull`.
2. Ändra i `~/almost-there/plugins/<plugin>/skills/<skill>/`. Visa ändringen för användaren innan du committar.
3. Commit med ett meddelande som säger vad som ändrats och varför, sedan `git push`.
4. Kör `/plugin marketplace update almost-there` så att ändringen syns här också.

**Skillen måste fungera på en ny dator där bara Claude Code finns.** Förutsätt inget som
råkar finnas hos den som skriver: inte Obsidian, inte särskilda datorer eller servrar,
inte Tailscale, lokala AI-modeller, egna sökvägar, egna skript eller konton.
Behöver skillen ett verktyg (till exempel Scrapling för att hämta webbsidor) ska det följa med
i skillpaketet: egna skript i `scripts/`, installation och användning i `references/` eller i
SKILL.md. Installera Python-beroenden med uv (`uv run --with ...`), inte med systemets Python,
och helst utan administratörslösenord. Går verktyget inte att installera ska skillen fungera
utan det och säga vad som saknas. Spara resultat där användaren väljer.
Granska ändringen mot den här regeln innan du committar.

Varje commit blir en ny version, så de andra får ändringen automatiskt. Ändra aldrig något
som inte gäller skillen, och lägg aldrig in personuppgifter, inspelningar eller ansökningstext.

En ny skill: lägg den som ett eget plugin under `plugins/`, med `.claude-plugin/plugin.json`,
och lägg till den i `.claude-plugin/marketplace.json` och i tabellen i README.

## Privat repo

Gäller bara om repot är privat.

1. Användaren behöver ett GitHub-konto och måste ha tackat ja till inbjudan (kommer via mejl).
2. Installera GitHub CLI: `brew install gh` om Homebrew finns. Installera inte Homebrew på egen hand.
3. Be användaren köra `! gh auth login` och följa webbläsarinloggningen, sedan `! gh auth setup-git`.
4. Automatisk uppdatering i bakgrunden kräver dessutom en token i miljön. Lägg
   `export GITHUB_TOKEN=$(gh auth token)` i `~/.zshrc` efter att ha frågat användaren.
