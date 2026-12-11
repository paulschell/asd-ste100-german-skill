# Deutsche Schreibregeln: Herleitung und Quellen

Diese Datei erklärt, wie die deutschen Regeln aus ASD-STE100 entstehen. ASD-STE100 definiert nur Englisch. Jede Regel hier ist eine Adaptation dieses Projekts.

## Was ASD-STE100 ist

ASD-STE100 ist eine kontrollierte Sprache. Die erste Ausgabe erschien 1986 als AECMA-Dokument PSC-85-16598. Heute pflegt die Simplified Technical English Maintenance Group (STEMG) der ASD den Standard. Die aktuelle Ausgabe ist Issue 9 (Januar 2025): 53 Schreibregeln in 9 Abschnitten und ein Wörterbuch mit rund 900 zugelassenen Wörtern. Das Wörterbuch steht nicht in diesem Repo, weil ASD die Weitergabe nicht erlaubt.

## Übernommen, angepasst, neu

| ASD-STE100 (Englisch) | Deutsch in diesem Skill | Art |
|---|---|---|
| 20 Wörter je Anweisung, 25 je Beschreibung | 18 und 23 Wörter | angepasst |
| Aktiv, Passiv nur bei unbekanntem Akteur | gleich, dazu „man“ vermeiden | angepasst |
| Kein Present Perfect | Perfekt erlaubt, Plusquamperfekt und Futur II vermeiden | angepasst |
| Verb statt Nomen (Regel 3.7) | Kein Nominalstil mit Funktionsverben („durchführen“, „erfolgen“, „vornehmen“) | angepasst |
| Keine Phrasal Verbs (Regel 9.3) | Entfällt. Deutsche Partikelverben haben eine feste Bedeutung. Stattdessen: Satzklammer kurz halten | ersetzt |
| Noun Clusters höchstens 3 Wörter | Komposita höchstens 3 Bestandteile | angepasst |
| Kein Semikolon (Regel 8.1) | gleich | übernommen |
| Ein Wort, eine Bedeutung | gleich, ohne Wörterbuch nur innerhalb eines Texts prüfbar | übernommen |
| Eine Anweisung pro Satz | gleich | übernommen |
| Keine Auslassungen | gleich, besonders Telegrammstil | übernommen |
| Hedges behalten (Erweiterung des Originalskills) | gleich, mit deutscher Hedge-Liste | übernommen |
| – | Kein Papierdeutsch | neu |
| – | „sollte“ und „ist zu …“ eindeutig machen | neu |
| – | Eine Anrede pro Text | neu |
| – | Keine Abkürzungen wie „bzw.“ im Fließtext | neu |

## Satzlänge

Der Leitfaden von [anvyxhq/asd-ste100-multilingual](https://github.com/anvyxhq/asd-ste100-multilingual) empfiehlt, die Grenze aus einem zweisprachigen Korpus abzuleiten statt zu schätzen. Europarl v7, Teilkorpus Deutsch-Englisch, 1.920.209 Satzpaare:

- Deutsch: 44.548.491 Wörter
- Englisch: 47.818.827 Wörter
- Verhältnis: 0,93

20 × 0,93 = 18,6 → **18 Wörter** für Anweisungen. 25 × 0,93 = 23,3 → **23 Wörter** für Beschreibungen. Der Linter nutzt 23 als Standard, weil er Anweisung und Beschreibung nicht unterscheiden kann. Für Anleitungen: `--max-words 18`.

Ein Wort ist ein Token zwischen Leerzeichen mit mindestens einem Buchstaben oder einer Ziffer. Inline-Code zählt nicht. Eine URL zählt als ein Wort.

## Warum Deutsch eigene Regeln braucht

**Komposita.** Deutsch schreibt Nomen-Ketten zusammen. Was im Englischen ein „noun cluster“ aus 5 Wörtern ist, ist im Deutschen ein Wort. Die Satzlänge allein erkennt das Problem nicht. Darum begrenzt der Skill die Bestandteile, nicht die Wörter. Der Linter erkennt nur Wörter ab 22 Buchstaben und Bindestrich-Ketten mit 4 oder mehr Teilen. Das ist eine Annäherung.

**Nominalstil.** Deutsches Fachdeutsch versteckt Handlungen in Nomen auf -ung und -ion mit einem leeren Verb: „eine Prüfung durchführen“, „die Installation erfolgt“, „zur Anwendung kommen“. Das entspricht Regel 3.7 von ASD-STE100, ist im Deutschen aber viel häufiger.

**Satzklammer.** Deutsche Verben stehen oft in zwei Teilen: „Schalten Sie das Gerät … aus.“ Je mehr Text dazwischen steht, desto später erfährt der Leser die Handlung. Der Linter prüft das nicht. Prüfen Sie es beim Umschreiben selbst.

**Perfekt.** Im Englischen trägt das Present Perfect eine zweite Bedeutung („und es gilt noch“). Im Deutschen ist das Perfekt die normale Vergangenheitsform. Ein Verbot würde steife Texte erzeugen und keine Mehrdeutigkeit entfernen.

**„sollte“.** Es bedeutet je nach Kontext Pflicht, Empfehlung oder Erwartung. Im Englischen trennen „must“, „should“ und „is expected to“ das deutlicher.

**Anrede.** Englisch hat nur „you“. Deutsch hat „Sie“, „du“ und den Infinitiv („Datei öffnen.“). Ein Wechsel lässt den Leser fragen, ob sich der Adressat geändert hat.

## Hedges

Diese Wörter zeigen die Sicherheit des Autors. Der Skill streicht sie nie und macht sie nie stärker. Der Linter meldet sie nie.

kann, können, könnte, könnten, möglicherweise, vielleicht, vermutlich, wahrscheinlich, eventuell (ausgeschrieben), unter Umständen (ausgeschrieben), in der Regel (ausgeschrieben), meist, oft, manchmal, scheint, anscheinend

„sollte“ ist eine Ausnahme: Es kann ein Hedge sein, aber auch eine Pflicht. Der Linter gibt einen Hinweis. Das Umschreiben entscheidet aus dem Kontext.

## Quellen

- [ASD-STE100, offizielle Seite](https://www.asd-ste100.org/)
- [ASD Europe: Simplified Technical English](https://www.asd-europe.org/standards-specifications/simplified-technical-english/)
- [Simplified Technical English, Wikipedia](https://en.wikipedia.org/wiki/Simplified_Technical_English)
- [Europarl Parallel Corpus, v7](https://www.statmt.org/europarl/)
- [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill): englischer Originalskill
- [anvyxhq/asd-ste100-multilingual](https://github.com/anvyxhq/asd-ste100-multilingual): Leitfaden für weitere Sprachen
