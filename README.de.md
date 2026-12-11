# asd-ste100-german-skill: Vereinfachtes technisches Deutsch für Agenten

[English](README.md)

Ein Skill für Claude Code. Er schreibt dichtes, mehrdeutiges Deutsch in kurze, eindeutige Sätze um. Er nutzt die Prinzipien von [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/). Er ist eine deutsche Version von [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill).

> **ASD-STE100 definiert nur Englisch.** Einen offiziellen deutschen STE-Standard gibt es nicht. Die deutschen Regeln in diesem Repo sind eine Adaptation. Für zertifizierte STE-Dokumentation nutzen Sie den echten Standard.

## Wofür

Ein Agent, ein System oder ein Mensch liest einen Text und kann nicht nachfragen. Beispiele sind Tool-Beschreibungen, Fehlermeldungen, System-Prompts, Anweisungen zwischen Agenten und Anleitungen. Ein Missverständnis kostet dann Zeit oder Geld.

Der Skill ist nicht für Werbetexte oder literarische Texte.

## Was der Skill tut

1. Er wählt einen Modus. **Streng** gilt für Anleitungen, Fehlermeldungen und Tool-Beschreibungen. **Stil** gilt für READMEs, PR-Beschreibungen und erklärende Texte.
2. Er prüft jeden Satz auf die Regeln in [`SKILL.md`](SKILL.md).
3. Er schreibt jeden markierten Satz um. Jede Tatsache, Bedingung und Einschränkung bleibt.
4. Er gibt nur den neuen Text aus. Auf Wunsch zeigt er eine Tabelle mit Regel, Vorher und Nachher.

Hedges wie „kann“, „möglicherweise“ oder „vermutlich“ bleiben immer. Eine Vermutung wird nie zu einer Tatsache.

## Die wichtigsten Regeln

| Regel | Vorher | Nachher |
|---|---|---|
| Verb statt Nominalstil | „Führen Sie eine Prüfung der Datei durch.“ | „Prüfen Sie die Datei.“ |
| Aktiv | „Die Datei wird vom Skript gelöscht.“ | „Das Skript löscht die Datei.“ |
| Kein Papierdeutsch | „Im Rahmen der Migration …“ | „Bei der Migration …“ |
| Kurze Komposita | „Datenbankverbindungskonfigurationsdatei“ | „Konfigurationsdatei für die Datenbankverbindung“ |
| „sollte“ festlegen | „Das Passwort sollte 12 Zeichen haben.“ | „Das Passwort muss 12 Zeichen haben.“ |
| Ein Wort, ein Begriff | „prüfen“, „überprüfen“, „verifizieren“ | immer „prüfen“ |
| Satzlänge | mehr als 23 Wörter | höchstens 18 (Anweisung) oder 23 (Beschreibung) |

Die Grenzen 18 und 23 sind die englischen Grenzen 20 und 25 mal 0,93. Der Faktor kommt aus dem Europarl-Korpus v7 (Deutsch-Englisch). Herleitung: [`references/schreibregeln.md`](references/schreibregeln.md).

## Installation

```bash
npx skills add paulschell/asd-ste100-german-skill
```

Oder kopieren Sie das Repo nach `~/.claude/skills/asd-ste100-de/`.

## Linter

```bash
python3 scripts/ste-lint-de.py --selftest
python3 scripts/ste-lint-de.py datei.md
python3 scripts/ste-lint-de.py --max-words 18 anleitung.md
```

Harte Befunde ergeben Exit-Code 1. Hinweise ändern den Exit-Code nicht. Der Linter meldet Hedges nie. Text in Code, in URLs und in deutschen Anführungszeichen prüft er nicht. Die Satzklammer und die Bedeutung prüft er nicht.

## Lizenz

MIT. Basiert auf [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) von Dustin Yuchen Teng (MIT). Das Wörterbuch von ASD-STE100 steht nicht in diesem Repo, weil ASD die Weitergabe nicht erlaubt.
