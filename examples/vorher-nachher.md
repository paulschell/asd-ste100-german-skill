# Vorher / Nachher

Alle Beispiele sind für diesen Skill geschrieben. Sie stammen nicht aus dem Standard und nicht aus einem echten System. Jeder Nachher-Text besteht den Linter ohne harten Befund:

```bash
grep -A1 '^\*\*Nachher:\*\*' examples/vorher-nachher.md | grep '^>' | sed 's/^> //' \
  | python3 scripts/ste-lint-de.py
```

## Teil 1: Regeln einzeln

| Regel | Vorher | Nachher |
|---|---|---|
| Nominalstil | „Führen Sie eine Überprüfung der Konfiguration durch.“ | „Prüfen Sie die Konfiguration.“ |
| Passiv mit bekanntem Akteur | „Die Datei wird vom Skript gelöscht.“ | „Das Skript löscht die Datei.“ |
| „man“ | „Danach startet man den Dienst neu.“ | „Starten Sie danach den Dienst neu.“ |
| Papierdeutsch | „Bezüglich der Migration ist seitens des Teams nichts zu tun.“ | „Das Team muss für die Migration nichts tun.“ |
| Kompositum | „Öffnen Sie die Datenbankverbindungskonfigurationsdatei.“ | „Öffnen Sie die Konfigurationsdatei für die Datenbankverbindung.“ |
| Satzklammer | „Schalten Sie das Gerät, nachdem Sie alle Dateien gespeichert haben, aus.“ | „Speichern Sie alle Dateien. Schalten Sie danach das Gerät aus.“ |
| „sollte“ als Pflicht | „Das Passwort sollte mindestens 12 Zeichen haben.“ | „Das Passwort muss mindestens 12 Zeichen haben.“ |
| „sollte“ als Erwartung | „Der Server sollte jetzt laufen.“ | „Der Server läuft jetzt wahrscheinlich.“ (Hedge bleibt) |
| „bzw.“ | „Starten bzw. stoppen Sie den Dienst.“ | „Starten Sie den Dienst. Wenn er läuft, stoppen Sie ihn.“ (nur wenn das gemeint ist) |
| Synonym-Wechsel | „Prüfen Sie die Datei. Kontrollieren Sie danach den Server.“ | „Prüfen Sie die Datei. Prüfen Sie danach den Server.“ |
| Hedge behalten | „Die Anfrage ist möglicherweise fehlgeschlagen.“ | unverändert |

## Teil 2: Texte für Agenten

### Beispiel A: Tool-Beschreibung

**Vorher:**
> Dieses Tool ermöglicht die nahtlose Synchronisierung des Zustands über die konfigurierten Backends hinweg, wobei im Falle eines erkannten Konflikts je nach eingestellter Strategie eine automatische Auflösung erfolgen kann oder der Konflikt zur manuellen Prüfung vorgelegt wird.

**Verstöße:**
- 36 Wörter, Grenze 23.
- Werbewort „nahtlos“.
- Nominalstil: „ermöglicht die Synchronisierung“, „eine Auflösung erfolgen“.
- Passiv ohne Akteur: „vorgelegt wird“.
- Zwei Handlungen in einem Satz.

„kann“ ist ein Hedge. Das Tool löst den Konflikt nicht sicher auf. Auch der Nachher-Text verspricht das nicht.

**Nachher:**
> Das Tool synchronisiert den Zustand der konfigurierten Backends. Wenn es einen Konflikt findet, liest es die eingestellte Strategie. Wenn die Strategie es erlaubt, kann das Tool den Konflikt selbst lösen. Wenn das Tool den Konflikt nicht löst, meldet es ihn zur manuellen Prüfung.

### Beispiel B: Fehlermeldung

**Vorher:**
> Bei der Verarbeitung Ihrer Anfrage ist möglicherweise ein Fehler aufgetreten, der eventuell auf eine Abweichung im erwarteten Datenformat zurückzuführen ist, welche durch eine veraltete Client-Version verursacht worden sein könnte.

**Verstöße:**
- 29 Wörter, Grenze 23.
- Nominalstil: „bei der Verarbeitung“.
- Passiv: „verursacht worden sein könnte“.
- Drei Aussagen in einem Satz.

„möglicherweise“, „eventuell“ und „könnte“ sind Hedges. Alle drei Unsicherheiten bleiben.

**Nachher:**
> Ihre Anfrage ist möglicherweise fehlgeschlagen. Die Ursache ist vielleicht ein Datenformat, das der Server nicht erwartet. Eine alte Version des Clients kann diesen Unterschied verursachen. Prüfen Sie die Version Ihres Clients.

### Beispiel C: Anweisung an einen Agenten

**Vorher:**
> Im Rahmen des Deployments ist vorab sicherzustellen, dass die Tests erfolgreich durchgelaufen sind und die Datenbankmigrationsskripte bzw. die Seed-Daten aktualisiert wurden; anschließend sollte das Release getaggt werden.

**Verstöße:**
- Papierdeutsch: „im Rahmen des“.
- „ist … sicherzustellen“: Pflicht oder Möglichkeit?
- Semikolon.
- „bzw.“: beide oder eins von beiden?
- Kompositum mit 4 Teilen: „Datenbankmigrationsskripte“.
- „sollte“: Pflicht oder Empfehlung?
- Drei Schritte in einem Satz.

Hier ist aus dem Kontext klar: Alle Schritte sind Pflicht, und „bzw.“ meint „und“. Prompts für Agenten nutzen oft „du“. Das ist in Ordnung, solange ein Text bei einer Anrede bleibt.

**Nachher:**
> Führe diese Schritte vor dem Deployment aus:
> 1. Stelle sicher, dass alle Tests bestanden sind.
> 2. Aktualisiere die Skripte für die Migration der Datenbank.
> 3. Aktualisiere die Seed-Daten.
> 4. Setze danach ein Tag auf das Release.

### Beispiel D: README

**Vorher:**
> Die Installation des Pakets erfolgt über pip, wobei man darauf achten sollte, dass eine aktuelle Python-Version zur Anwendung kommt, da es andernfalls unter Umständen zu Fehlern bei der Ausführung kommen kann.

**Verstöße:**
- 31 Wörter, Grenze 23.
- Nominalstil: „die Installation erfolgt“, „zur Anwendung kommt“, „zu Fehlern kommen“.
- „man“ und „sollte“.

„unter Umständen“ und „kann“ sind Hedges. Der Fehler tritt nicht sicher auf.

**Nachher:**
> Installieren Sie das Paket mit pip. Verwenden Sie dafür eine aktuelle Version von Python. Mit einer alten Version kann das Paket unter Umständen Fehler erzeugen.

`Unverändert: „unter Umständen“ und „kann“, weil der Fehler nicht sicher auftritt.`
