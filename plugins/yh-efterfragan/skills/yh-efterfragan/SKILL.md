---
name: yh-efterfragan
description: Underlag för efterfrågan i en ansökan om yrkeshögskoleutbildning eller kort kurs. Tar först in ansökan, beslut, intervjuer, bransch och region och bekräftar problembilden med användaren. Gör sedan ett brett svep i bakgrunden efter organisationer och personer som själva beskriver problemet, fördjupar där användaren vill och tar fram offentliga jobbkontakter. Använd när någon arbetar med en YH-ansökan, behöver belägg för branschens behov, vill hitta referenspersoner eller nya kontakter, eller skriver "/yh-efterfragan".
---

# Efterfrågan för en YH-ansökan

## Varför arbetet görs så här

En YH-utbildning ska bygga på ett behov som branschen själv har uttryckt, och branschen ska vara med och forma utbildningen. Frågan till branschen är alltså "vad behöver ni?", inte "vi har en utbildning som ni borde vilja ha".

Därför söker skillen bara efter **problemet**. Lösningen hålls utanför sökningen. Resultatet är belägg för att branschen beskriver problemet med egna ord, och personer som kan bekräfta det. Det är också lättare att få svar från någon som ombeds bekräfta en problembild än från någon som får en färdig lösning presenterad.

Arbetet har fyra faser. Gå aldrig vidare till nästa fas utan användarens ja.

1. **Intag:** samla underlag och förstå branschen.
2. **Bekräftelse:** användaren bekräftar problembilden.
3. **Brett svep:** täck så mycket yta som möjligt, i bakgrunden.
4. **Fördjupning:** gräv där användaren vill, i bakgrunden.

**Belasta inte användaren med sökteknik.** Sökord, översättningar och sökplaner är ditt arbete. Användaren behöver bara ta ställning till problembilden och till vad som ska fördjupas.

## Förutsättningar

Kontrollera detta innan fas 1 och säg till användaren om något saknas:

- **Webbsökning:** måste vara påslagen. I claude.ai slås den på i verktygsmenyn i chatten. Ingen extern söktjänst behövs.
- **Underlag som filer:** ansökan, beslut och intervjuer som PDF eller Word. Med många filer är ett Projekt i claude.ai bäst, eftersom filerna då finns kvar mellan chattarna.
- **Var resultatet hamnar:** i claude.ai skapar du en fil som användaren laddar ner. Du kan inte spara direkt i användarens mappar. I Claude Code sparar du där användaren säger.

Researchen tar ofta mer än en chatt. Spara därför researchfilen efter varje fas, så att arbetet kan fortsätta i en ny chatt utifrån filen.

## Fas 1: Intag

Ställ en eller två frågor i taget. Läs varje underlag innan du frågar vidare.

**Underlag. Be om filerna:**

1. **Förra årets ansökan i sin helhet.** Den visar hur problemet beskrevs och vilka belägg som användes.
2. **MYH:s beslut.** Ibland säger beslutet exakt vad som saknades. Ofta står det bara att andra ansökningar inom området var bättre. Gör i så fall en egen bedömning: läs ansökan mot MYH:s bedömningsgrunder och prioriteringar för den aktuella omgången (finns på myh.se) och peka ut de svagaste delarna. Säg tydligt att det är din bedömning och inte MYH:s.
3. **Intervjuer, avsiktsförklaringar och anteckningar från förra året.** Här står de ord som branschen faktiskt använder om problemet. Notera också vilka personer och organisationer som redan är med, så att de inte kommer tillbaka som nya fynd.
4. **Årets utkast eller utbildningsbeskrivning, om det finns.**

**Avgränsning. Fråga:**

5. **Region.** Vilket område ansökan gäller. Föreslå en funktionell analysregion (FA-region) från SCB och hämta listan över kommuner från SCB i stället för att gissa.
6. **Exakt vilka organisationer.** Bransch, men också storlek, ägarform, verksamhetstyp och vilka som inte är intressanta. Ett exempel är "bara företag med egen produktutveckling, inte konsultbolag under 10 anställda".
7. **Vilka roller.** Vem på organisationen har problemet, och vem kan tala för organisationens kompetensbehov?

**Leverans. Fråga:**

8. **Var och hur researchen ska sparas.** Till exempel en mapp på datorn, ett Word-dokument eller en Google-mapp. Använd Markdown om användaren inte har en preferens.

**Förstå branschen innan du söker på problemet.** Ta reda på hur branschen kommunicerar. I den här fasen söker du bara på branschen. Problemet söker du på först i fas 3.

- **Kanaler:** var personer i branschen säger saker offentligt. Det kan vara LinkedIn, pressmeddelanden, bloggar, YouTube, poddar, fackpress eller mässor och konferenser.
- **Branschorganisationer:** vilka som talar för branschen och publicerar rapporter, kompetensbehovsanalyser eller remissvar.
- **Språk:** vilka ord branschen använder om sitt arbete, sina roller och sina problem.

Ställ en öppen fråga: "Känner du till någon kanal, organisation eller person som jag bör titta på?" Användaren behöver inte kunna svara.

## Fas 2: Bekräftelse (obligatorisk)

Lägg fram problembilden och vänta på användarens ja innan du söker:

- **Problemet i en mening**, som användaren själv skulle beskriva det.
- **Två eller tre varianter, som om någon i branschen sa det.** Använd branschens ord och vardagliga exempel, till exempel hur en driftchef, en HR-ansvarig eller en projektledare skulle säga det. Ta inte med utbildningens begrepp.
- **Avgränsningen i en rad:** region, typ av organisationer och roller.

Fråga: "Stämmer det här? Är det något du skulle säga annorlunda?" Uppdatera och fråga igen om användaren ändrar något.

Det här bestämmer du själv utan att fråga, men skriv det i researchfilens metoddel:

- Sökord och en översättningstabell från utbildningens ord till branschens ord.
- Vad du inte söker på: utbildningens namn, dess centrala begrepp och allt som beskriver lösningen.
- Vilka svagheter i förra ansökan researchen ska täcka.

## Fas 3: Brett svep (i bakgrunden)

Målet är att täcka så mycket yta som möjligt inom region, bransch och problembild. Gräv inte djupt någonstans ännu.

**Kör i bakgrunden så att användaren kan fortsätta arbeta:**

- **Claude Code:** starta sökningen som bakgrundsagenter, gärna flera parallellt uppdelade efter källtyp eller del av regionen. Säg till användaren att arbetet pågår och att du hör av dig när det är klart.
- **claude.ai:** sökningen körs i den här chatten och tar en stund. Säg det, och att användaren kan arbeta i en annan chatt eller flik under tiden.

**Sök bara på problemet.** Använd branschens ord. Sök aldrig på utbildningens namn eller lösningens begrepp. Om en källa själv nämner en liknande lösning kan du notera det, men sök inte efter det.

Källtyper att gå igenom:

- Branschorganisationers rapporter, kompetensbehovsanalyser och uttalanden.
- Organisationernas egna strategier, årsredovisningar, pressmeddelanden och jobbannonser.
- Personer som uttalar sig i fackpress, på LinkedIn, i poddar, på YouTube eller i konferensprogram.
- Nationellt underlag, till exempel myndighetsrapporter och forskning, som visar att problemet är större än en organisation.

För varje fynd: källa med länk och datum, ordagrant citat (med sidnummer om det är en PDF), organisation och person om någon nämns. **Läs själva källan.** En sökträff räcker inte som belägg.

**Namn och kontakter:** notera varje person som uttrycker problemet, med de kontaktuppgifter du hittar på vägen. Sök inte efter kontaktuppgifter i det här skedet. Det görs i fördjupningen.

**Sidor som inte går att hämta:** vissa sidor blockerar vanlig hämtning eller kräver JavaScript. Kör du i Claude Code kan du använda Scrapling, se `references/scrapling.md`. Om det inte fungerar, eller om sidan kräver inloggning, notera sidan som en lucka. Logga aldrig in på någons konto för att hämta innehåll, och gissa aldrig vad en sida innehåller.

**Avsluta svepet** med att spara researchfilen (se Researchfilen nedan) och lägg fram en kort översikt för användaren:

- Var spåren var starkast och var det var tunt.
- De två eller tre ställen som verkar mest värda att gräva i, och varför. Det kan vara en organisation, en person, ett dokument eller en kanal.

Fråga: "Vill du att jag fördjupar något av det här, eller något annat?"

## Fas 4: Fördjupning (i bakgrunden)

Gräv bara där användaren har valt. Kör i bakgrunden på samma sätt som i fas 3.

- Läs organisationens egna dokument i sin helhet, inte bara det som träffade i svepet.
- Leta upp fler personer i organisationen som äger frågan, och kontrollera deras titlar.
- Ta fram kontaktuppgifter enligt avsnittet nedan.

Uppdatera researchfilen och fråga om något mer ska fördjupas.

## Researchfilen

Spara där användaren bestämde i fas 1. Ta med:

- **Huvudfynd:** högst tre punkter.
- **Mot förra årets svagheter:** en tabell med svagheten i ena kolumnen och beläggen i den andra. Säg rakt ut vad research inte kan lösa. Källor visar att problemet finns, men inte att någon vill skicka personal till just den här utbildningen. Det måste branschen själv säga, till exempel i avsiktsförklaringar.
- **Belägg:** branschövergripande först, sedan per organisation, med citat och länk.
- **Orden de använder:** översättningstabellen, uppdaterad med det du faktiskt hittade.
- **Personer:** se nedan.
- **Luckor:** var du inte sökte eller inte hittade något. "Inget hittat" efter en ytlig sökning betyder inte att problemet saknas där.
- **Metod:** datum, sökord, källtyper och vad som är verifierat.

Kontrollera alla citat mot källtexten innan du lämnar över filen.

## Kontaktuppgifter

Ta bara med uppgifter som personen själv eller arbetsgivaren har publicerat i tjänsten: namn, titel, organisation, jobbmejl och jobbtelefon. Inga privata uppgifter, inga gissade mejladresser och inget från personsökningstjänster.

| Namn | Organisation och avdelning | Titel (källa, datum) | Vad personen har sagt om problemet | Jobbkontakt |
|---|---|---|---|---|

- Ange källa och datum för titeln. Markera det som är äldre än ett år med "kontrollera före kontakt".
- Rangordna efter vem som kan tala för organisationens kompetensbehov. Någon med mandat, eller som äger frågan, väger tyngre än någon som bara syns i ett projekt.
- Påminn användaren om att bara spara uppgifter om dem som faktiskt ska kontaktas, och att ta bort resten när ansökan är klar.

## När användaren ska skriva till någon

Om användaren vill ha hjälp med ett första mejl:

- Börja i mottagarens egen problembeskrivning, med deras ord och gärna med en hänvisning till det de har sagt eller skrivit.
- Be dem bekräfta eller nyansera problembilden. Presentera ingen färdig utbildning.
- Använd inte utbildningens begrepp.
- Ämnesraden ska se ut som när en människa skriver: två till fyra ord, till exempel "Fråga om er omvärldsanalys". Ingen säljton.

## Improving this skill

This skill is shared through https://github.com/OlaJanson/almost-there. If the user wants to change or improve it, follow the section "Ändra en skill" in that repo's INSTALLERA.md: edit in the cloned repo, show the user the change, commit and push. Never edit the installed plugin copy, it is overwritten on update.
