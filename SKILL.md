---
name: asd-ste100-de
description: "Schreibt mehrdeutiges oder dichtes deutsches Fachdeutsch in vereinfachtes technisches Deutsch nach den Prinzipien von ASD-STE100 um: kurze Sätze, aktiv, ein Wort für einen Begriff, kein Nominalstil, kein Papierdeutsch, Hedges bleiben erhalten. Für Texte, die ein Agent, ein System oder ein Mensch ohne Rückfrage verstehen muss: Tool-Beschreibungen, Fehlermeldungen, Anweisungen zwischen Agenten, System-Prompts, Statusberichte, Anleitungen. Auslöser: STE auf Deutsch, vereinfachtes Deutsch, einfacher formulieren, eindeutig formulieren, Papierdeutsch entfernen, so umschreiben, dass ein Agent es nicht falsch liest. Nicht für Werbe- oder literarische Texte."
metadata:
  version: 0.1.0
---

# Vereinfachtes technisches Deutsch (nach ASD-STE100)

ASD-STE100 (Simplified Technical English) ist ein Standard für kontrollierte Sprache aus der Luft- und Raumfahrt. Er verhindert, dass ein Techniker eine Anweisung falsch versteht. Er entfernt die zwei größten Ursachen für Missverständnisse: Wörter mit mehreren Bedeutungen und Sätze mit mehreren möglichen Strukturen.

**ASD-STE100 definiert nur Englisch.** Einen offiziellen deutschen Standard gibt es nicht. Dieser Skill überträgt die Prinzipien auf Deutsch. Alle deutschen Regeln sind eine Adaptation dieses Projekts, keine Regeln von ASD-STE100. Er basiert auf [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) (MIT).

Deutsch hat eigene Fehlerquellen, die es im Englischen nicht gibt. Dazu gehören lange Komposita, Nominalstil, Satzklammer, das mehrdeutige „sollte“ und die Wahl der Anrede. Darum übersetzt dieser Skill die englischen Regeln nicht, sondern ersetzt sie dort, wo Deutsch anders funktioniert.

## Wann verwenden

- Ein Text wirkt dicht, verschachtelt, bürokratisch oder mehrdeutig.
- Ein Agent, eine Übersetzung oder ein Leser ohne Rückfragemöglichkeit liest den Text, und ein Missverständnis kostet etwas.
- Sie schreiben einen Prompt, eine Tool-Beschreibung oder eine Fehlermeldung auf Deutsch.

Nicht für Werbetexte, literarische Texte oder Texte, bei denen Ton und Stil der Zweck sind.

## Zwei Modi

Wählen Sie den Modus vor dem Umschreiben. Sagt der Nutzer nichts, leiten Sie ihn aus der Textart ab. Nennen Sie den Modus nur, wenn der Nutzer die Regeltabelle verlangt.

**Streng**: Anleitungen, Fehlermeldungen, Tool-Beschreibungen, Anweisungen zwischen Agenten, Sicherheitshinweise. Alle Regeln gelten, auch die Wortgrenzen und „ein Wort, ein Begriff“.

**Stil**: READMEs, PR-Beschreibungen, Changelogs, erklärende Texte. Die Strukturregeln gelten voll. Die Wortschatzregeln sind nur eine Richtung.

## Strukturregeln: voll anwenden

| Regel | So | Nicht so |
|---|---|---|
| Satzlänge | Anweisungen höchstens 18 Wörter, Beschreibungen höchstens 23 Wörter | Lange Sätze mit mehreren Nebensätzen |
| Ein Schritt pro Satz | „Öffnen Sie die Datei. Lesen Sie Zeile 3.“ | „Öffnen Sie die Datei und lesen Sie Zeile 3, dann prüfen Sie …“ |
| Aktiv | „Der Agent löscht die Datei.“ | „Die Datei wird (vom Agenten) gelöscht.“ Passiv nur, wenn der Akteur unbekannt oder unwichtig ist |
| Kein „man“ | „Starten Sie den Dienst.“ / „Das Skript startet den Dienst.“ | „Man startet den Dienst.“ |
| Verb statt Nominalstil | „Prüfen Sie die Datei.“ | „Führen Sie eine Prüfung der Datei durch.“ / „Die Prüfung erfolgt …“ |
| Kein Papierdeutsch | „für“, „bei“, „zu“, „mit“ | „im Rahmen von“, „seitens“, „bezüglich“, „hinsichtlich“, „zwecks“ |
| Kurze Komposita | Höchstens 3 Bestandteile: „Datenbankverbindung“, „Datei für die Konfiguration der Datenbank“ | „Datenbankverbindungskonfigurationsdatei“ |
| Satzklammer kurz halten | Verbteile nah zusammen: „Schalten Sie das Gerät aus, bevor Sie den Stecker ziehen.“ | „Schalten Sie das Gerät, nachdem Sie alle offenen Dateien gespeichert und die Verbindung getrennt haben, aus.“ |
| Bedingung zuerst | „Wenn der Test fehlschlägt, führen Sie Schritt 3 aus.“ | „Führen Sie Schritt 3 aus, wenn der Test fehlschlägt.“ |
| Keine Semikolons | Zwei Sätze | Semikolon (ASD-STE100 verbietet es ganz, Regel 8.1) |
| Keine Auslassungen | Subjekt, Verb und Artikel bleiben | Telegrammstil: „Datei nicht gespeichert, Neustart erforderlich.“ |
| Eine Anrede | Durchgehend „Sie“ oder durchgehend „du“ oder durchgehend Infinitiv („Datei öffnen.“) | Wechsel der Anrede im selben Text |
| Hedges behalten | „Die Anfrage ist **möglicherweise** fehlgeschlagen.“ bleibt so | Aus einer Vermutung eine Tatsache machen |
| Absätze | Ein Thema pro Absatz, höchstens 6 Sätze | Mehrere Themen in einem Absatz |
| Listen für Abfolgen | Ab 3 Schritten oder Bedingungen eine nummerierte Liste | Eine Abfolge in einem Satz |

Die Wortgrenzen 18 und 23 sind die englischen Grenzen 20 und 25 mal 0,93. Der Faktor kommt aus dem Europarl-Korpus (v7, Deutsch-Englisch): 44.548.491 deutsche zu 47.818.827 englischen Wörtern. Deutsche Sätze haben für denselben Inhalt weniger, aber längere Wörter.

## Zeitformen

Präsens für Anweisungen und Beschreibungen. Für Vergangenes gilt das Perfekt: Es ist die normale Vergangenheitsform im Deutschen, anders als das englische Present Perfect. Präteritum ist ebenfalls erlaubt. Vermeiden Sie Plusquamperfekt und Futur II. Das Futur I nur, wenn die Zeit wichtig ist. Sonst reicht das Präsens: „Der Job startet um 3 Uhr.“

## Modalverben

| Wort | Bedeutung festlegen |
|---|---|
| „muss“ | Pflicht. Behalten. |
| „kann“, „könnte“, „möglicherweise“, „vermutlich“ | Möglichkeit oder Unsicherheit. **Immer behalten.** Nie streichen, nie verstärken. |
| „sollte“ | Mehrdeutig. Entscheiden Sie aus dem Kontext: Pflicht → „muss“. Empfehlung → „Wir empfehlen, …“. Erwartung („Der Server sollte jetzt laufen.“) → das ist ein Hedge, behalten Sie die Unsicherheit. Ist die Bedeutung nicht klar, lassen Sie „sollte“ stehen und melden Sie es. |
| „ist zu …“ / „sind zu …“ | Mehrdeutig zwischen Pflicht und Möglichkeit. Ersetzen durch „muss“ oder „kann“. |
| „darf nicht“ / „muss nicht“ | Nicht verwechseln: „darf nicht“ ist ein Verbot, „muss nicht“ ist keine Pflicht. |

## Wortschatzregeln: nur als Richtung

Es gibt kein deutsches STE-Wörterbuch. Auch das englische Wörterbuch von ASD-STE100 (rund 900 Wörter) steht nicht in diesem Repo: ASD erlaubt die Weitergabe nicht.

| Regel | So | Nicht so |
|---|---|---|
| Ein Wort, ein Begriff | Immer „prüfen“, immer „Benutzer“, immer „Verzeichnis“ | „prüfen“, „überprüfen“, „kontrollieren“, „verifizieren“ für dieselbe Handlung |
| Einfaches Wort | „verwenden“, „erhalten“, „beginnen“ | „verwenden“ ist gut, „unter Zuhilfenahme von“ nicht. Auch: „vermittels“, „vorab“, „vorliegend“ |
| Keine Abkürzungen im Fließtext | „oder“, „gegebenenfalls“ → besser die Bedingung nennen | „bzw.“, „ggf.“, „evtl.“, „i. d. R.“. „bzw.“ kann „oder“ oder „und jeweils“ heißen |
| Keine doppelte Verneinung | „Das ist möglich.“ | „Das ist nicht unmöglich.“ |
| Fachbegriffe | Notwendige Fachwörter behalten, auch englische wie „deployen“ oder „Commit“. Beim ersten Vorkommen einmal erklären, wenn sie nicht allgemein bekannt sind | Fachwort ohne Erklärung oder für dasselbe Ding mal Deutsch, mal Englisch |
| Keine Werbewörter | Den Messwert nennen | „nahtlos“, „leistungsstark“, „robust“, „innovativ“, „blitzschnell“ |

## Prüfliste

Prüfen Sie vor dem Umschreiben diese sieben Punkte. Jeder ist mechanisch: Sie können auf das Wort zeigen.

1. **Synonym-Wechsel**: ein Ding, mehrere Namen („Benutzer“, „Nutzer“, „Anwender“).
2. **Nominalstil**: „eine Prüfung durchführen“, „zur Anwendung kommen“, „die Installation erfolgt“.
3. **Papierdeutsch**: „im Rahmen“, „seitens“, „bezüglich“, „hinsichtlich“, „zwecks“.
4. **Passiv und „man“**: Wer handelt?
5. **Lange Sätze und weite Satzklammer**: mehr als 18 oder 23 Wörter, Verbteile weit getrennt.
6. **Komposita mit mehr als 3 Teilen**.
7. **„sollte“, „ist zu“, „bzw.“**: Bedeutung festlegen.

## Ablauf

1. Wählen Sie den Modus.
2. Lesen Sie den Text einmal ganz und verstehen Sie, was er danach noch sagen muss.
3. Gehen Sie Satz für Satz vor. Markieren Sie jeden Verstoß gegen die Tabellen und die Prüfliste. Für einen mechanischen ersten Durchlauf: `python3 scripts/ste-lint-de.py` (Datei oder stdin, `--json`, `--baseline N`, `--disable regel1,regel2`, `--max-words 18` für Anleitungen). Der Linter meldet Hedges nie. Text in deutschen Anführungszeichen („…“, »…«) prüft er nicht, weil er ein Zitat ist.
4. Schreiben Sie jeden markierten Satz um. Die Bedeutung bleibt genau gleich.
   - **Prüfen Sie die Modalität, bevor Sie umschreiben.** „Kann“, „möglicherweise“, „vermutlich“ zeigen die Sicherheit des Autors. Ein kürzerer Satz, der aus einer Vermutung eine Tatsache macht, ist eine andere Aussage.
   - Fügen Sie keine Tatsache hinzu. Nennen Sie keine Ursache, Häufigkeit oder Wirkung, die der Ausgangstext nicht nennt.
   - Würde ein kürzerer Satz eine Bedingung, eine Zahl oder eine Einschränkung verlieren, behalten Sie die längere Form und melden Sie es.
   - Nennt der Ausgangstext keinen Akteur, erfinden Sie keinen. Lassen Sie dann das Passiv stehen.
5. Geben Sie den umgeschriebenen Text aus (siehe Ausgabe).
6. Erfüllt der Text die Regeln schon, sagen Sie das. Ändern Sie dann nichts.

## Ausgabe

**Standard: nur der umgeschriebene Text.** Keine Einleitung, keine Modusangabe, keine Zusammenfassung der Änderungen, kein Angebot am Ende.

Es gibt nur eine erlaubte Ergänzung. Wenn Sie in Schritt 4 eine längere Form absichtlich behalten haben, schreiben Sie nach dem Text eine Zeile `Unverändert:`. Nennen Sie darin die Stelle und die Information, die sonst verloren ginge.

**Auf Wunsch: die Regeltabelle.** Fragt der Nutzer nach den Gründen („zeig die Änderungen“, „welche Regeln“, „vorher/nachher“), geben Sie stattdessen diese Tabelle aus:

```markdown
| Regel | Vorher | Nachher |
|---|---|---|
| Nominalstil | „Führen Sie eine Prüfung der Datei durch.“ | „Prüfen Sie die Datei.“ |
| Passiv mit bekanntem Akteur | „Die Datei wird vom Skript gelöscht.“ | „Das Skript löscht die Datei.“ |

Modus: Streng. 7 Verstöße.
```

Darunter eine Zeile zu allem, was Sie absichtlich nicht vereinfacht haben, mit Grund.

## Grenzen

**Der Skill:**
- schreibt mehrdeutiges Deutsch in kurze, eindeutige, aktive Sätze um,
- gibt standardmäßig nur den Text aus und nennt die Regeln auf Wunsch,
- behält jede Tatsache, Bedingung, Einschränkung und die Stärke jedes Hedges,
- schlägt bei Fachbegriffen eine Erklärung in einer Zeile vor.

**Der Skill nicht:**
- gibt sich als offizieller deutscher STE-Standard aus. Es gibt keinen.
- gibt das ASD-STE100-Wörterbuch wieder.
- vereinfacht Werbe- oder literarische Texte.
- streicht still eine Sicherheitsbedingung, eine Ausnahme oder eine Einschränkung.
- macht aus „ist möglicherweise fehlgeschlagen“ ein „ist fehlgeschlagen“.
- macht schwachen Inhalt gut. Ein leerer Absatz bleibt nach dem Umschreiben leer, nur kürzer. Sagen Sie das, statt ihn zu polieren.
- kürzt über die Klarheit hinaus. Das Ziel ist Eindeutigkeit, nicht Kürze.

## Weitere Dateien

- **`references/schreibregeln.md`**: Herleitung der deutschen Regeln, Bezug zu ASD-STE100 und Quellen.
- **`examples/vorher-nachher.md`**: Beispiele für Tool-Beschreibung, Fehlermeldung, Agentenanweisung und README.
- **`scripts/ste-lint-de.py`**: Linter nur mit Python-Standardbibliothek. Hart (Exit 1): Semikolon, Satzlänge, Werbewörter, Nominalstil, Papierdeutsch, Synonym-Wechsel, gemischte Anrede, Konjunktion am Ende eines Listenpunkts. Nur Hinweis: Passiv, „man“, „sollte“, „ist zu“, Plusquamperfekt/Futur II, doppelte Verneinung, Abkürzungen, lange Komposita. `--selftest` prüft, dass Hedges ohne Befund bleiben.
