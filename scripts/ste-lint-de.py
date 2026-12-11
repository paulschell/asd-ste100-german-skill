#!/usr/bin/env python3
"""ste-lint-de: Linter für vereinfachtes technisches Deutsch nach den Prinzipien von ASD-STE100.

ASD-STE100 definiert nur Englisch. Die deutschen Regeln hier sind eine Adaptation,
kein offizieller Standard. Der Linter prüft nur Struktur, keine Bedeutung.

Aufruf:
    ste-lint-de.py FILE...             # Dateien prüfen
    cat text.md | ste-lint-de.py       # stdin prüfen
    ste-lint-de.py --json FILE         # Befunde als JSON
    ste-lint-de.py --baseline 5 FILE   # erst bei mehr als 5 harten Befunden fehlschlagen
    ste-lint-de.py --disable passive-voice,should-modal FILE
    ste-lint-de.py --max-words 18 FILE # Grenze für Anweisungen statt Beschreibungen
    ste-lint-de.py --selftest

Exit-Code 0: harte Befunde <= baseline. 1: mehr harte Befunde. 2: Aufruffehler.
Hinweise ("advisory") ändern den Exit-Code nie. Hedges ("kann", "möglicherweise",
"vermutlich") meldet der Linter nie: Unsicherheit ist Inhalt, kein Stil.

Nur Python-Standardbibliothek.
"""

import argparse
import json
import re
import sys

HARD = "advisory-free"
ADVISORY = "advisory"

# Satzlänge: ASD-STE100 erlaubt 20 Wörter (Anweisungen) und 25 Wörter (Beschreibungen).
# Europarl v7 de-en: 44.548.491 deutsche zu 47.818.827 englischen Wörtern, Faktor 0,93.
# 20 * 0,93 = 18,6 -> 18. 25 * 0,93 = 23,3 -> 23.
MAX_WORDS_DESCRIPTION = 23
MAX_WORDS_INSTRUCTION = 18

I = re.IGNORECASE

# (rule_id, level, pattern, message)
RULES = [
    ("semicolon", HARD, re.compile(r";"),
     "Semikolon. Schreiben Sie zwei Sätze."),
    ("marketing-adjective", HARD, re.compile(
        r"\b(nahtlos\w*|leistungsstark\w*|hochmodern\w*|innovativ\w*|revolution[äa]r\w*|"
        r"bahnbrechend\w*|mühelos\w*|blitzschnell\w*|erstklassig\w*|branchenführend\w*|"
        r"einzigartig\w*|robust\w*|intuitiv\w*|spielend leicht|state-of-the-art|cutting-edge)", I),
     "Werbewort. Löschen Sie es oder nennen Sie den Messwert."),
    ("nominalization", HARD, re.compile(
        r"\b\w+(?:ung|ion)(?:en)?\b[^.!?:]{0,40}?\b(?:durchzuführen|durchführen|durchgeführt|durchführt|"
        r"vorzunehmen|vornehmen|vorgenommen|vornimmt|erfolgt|erfolgen|erfolgte|erfolgten)\b"
        r"|\bführ(?:e|en|t|st)?\b(?:\s+Sie)?\s[^.!?:]{0,60}?\b\w+ung(?:en)?\b[^.!?:]{0,30}?\bdurch\b"
        r"|\bnimm(?:t)?\b[^.!?:]{0,60}?\b\w+ung(?:en)?\b[^.!?:]{0,30}?\bvor\b"
        r"|\bzur\s+(?:Anwendung|Durchführung|Ausführung|Anzeige|Verwendung)\s+"
        r"(?:kommen|kommt|kam|bringen|bringt|gebracht|gelangen|gelangt)\b"
        r"|\b(?:kommen|kommt|kam|kamen|bringen|bringt|gelangen|gelangt)\s+(?:\w+\s+){0,3}?zur\s+"
        r"(?:Anwendung|Durchführung|Ausführung|Anzeige|Verwendung)\b"
        r"|\b(?:findet|finden)\s+Verwendung\b|\bVerwendung\s+finden\b"
        r"|\bin\s+Kenntnis\s+(?:setzen|setzt|gesetzt)\b", I),
     "Nominalstil (Funktionsverbgefüge). Nutzen Sie das Verb: 'prüfen' statt 'eine Prüfung durchführen'."),
    ("officialese", HARD, re.compile(
        r"\b(im\s+Rahmen\s+(?:des|der|von|eines|einer)|seitens|bezüglich|hinsichtlich|diesbezüglich|"
        r"zwecks|unter\s+Zuhilfenahme|vermittels|nach\s+erfolgter|nach\s+erfolgtem|"
        r"in\s+Bezug\s+auf|an\s+dieser\s+Stelle\s+sei)\b", I),
     "Papierdeutsch. Schreiben Sie 'für', 'bei', 'zu', 'mit', 'nach' oder nennen Sie den Akteur."),
    ("passive-voice", ADVISORY, re.compile(
        r"\b(?:wird|werden|wurde|wurden|worden)\b[^.!?:]{0,60}?"
        r"\b(?!(?:gehen|geben|gelten|gewinnen|genügen|gehören|gefallen|geraten|geschehen|"
        r"gelingen|genießen|gestalten|gestatten|gebrauchen|gewähren|gegen|genauen)\b)"
        r"(?:\w*ge\w+(?:t|en)|\w+iert)\b"
        r"|\b\w+(?:t|en)\s+(?:wird|werden|wurde|wurden|worden)(?=\s*[,.!?)]|\s*$)", I),
     "Passiv. Nennen Sie den Akteur und schreiben Sie aktiv, wenn der Akteur bekannt ist."),
    ("zu-infinitive-obligation", ADVISORY, re.compile(
        r"\b(?:ist|sind|war|waren)\s+(?:\w+\s+){0,3}?(?:zu\s+\w+en|\w+zu\w+en)\b", I),
     "'ist zu ...' lässt offen, ob Pflicht oder Möglichkeit. Schreiben Sie 'muss' oder 'kann'."),
    ("impersonal-man", ADVISORY, re.compile(r"\bman\b"),
     "'man' versteckt den Akteur. Nennen Sie den Akteur oder nutzen Sie den Imperativ."),
    ("should-modal", ADVISORY, re.compile(r"\bsollte(?:n|st|t)?\b", I),
     "'sollte' ist mehrdeutig: Pflicht ('muss'), Empfehlung ('wir empfehlen') oder Erwartung. "
     "Ist es eine Erwartung, bleibt es ein Hedge: nicht in eine Tatsache umwandeln."),
    ("compound-tense", ADVISORY, re.compile(
        r"\b(?:hatte|hatten|hattest|hattet)\b[^.!?:]{0,60}?\bge\w+(?:t|en)\b"
        r"|\b(?:wird|werden)\b[^.!?:]{0,60}?\b\w+(?:t|en)\s+(?:haben|sein)\b", I),
     "Plusquamperfekt oder Futur II. Nutzen Sie Präsens, Perfekt oder Präteritum."),
    ("double-negation", ADVISORY, re.compile(
        r"\bnicht\s+un(?!bedingt|ter|d\b|s\b|ser|sere|seren|serem|serer|ten)\w+", I),
     "Doppelte Verneinung. Formulieren Sie positiv, aber behalten Sie die Stärke der Aussage."),
    ("abbreviation", ADVISORY, re.compile(
        r"\b(?:bzw|ggf|evtl|o\.\s?ä|u\.\s?U|i\.\s?d\.\s?R|z\.\s?T|u\.\s?a)\.", I),
     "Abkürzung. Schreiben Sie das Wort aus. 'bzw.' ist mehrdeutig ('oder' oder 'und jeweils')."),
    ("long-compound", ADVISORY, re.compile(
        r"(?-i:\b[A-ZÄÖÜ][a-zäöüß]{21,}\b)|\b[\wäöüÄÖÜß]+(?:-[\wäöüÄÖÜß]+){3,}\b"),
     "Langes Kompositum (vermutlich mehr als 3 Bestandteile). Gliedern oder umschreiben: "
     "'Datei für die Konfiguration der Datenbank'."),
]

# Synonym-Rotation: mehrere Wörter für denselben Begriff in einer Datei.
SYNONYM_GROUPS = [
    ("prüfen", [r"\b(?:ge)?prüf\w*", r"\b(?:über)prüf\w*", r"\b(?:ge)?verifizier\w*", r"\b(?:ge)?check(?:t|en|e|st)?\b"]),
    ("Benutzer", [r"(?-i:\bBenutzer\w*)", r"(?-i:\bNutzer\w*)", r"(?-i:\bAnwender\w*)", r"(?-i:\bUser\b)"]),
    ("Verzeichnis", [r"(?-i:\bOrdner\w*)", r"(?-i:\bVerzeichnis\w*)"]),
]
SYNONYM_GROUPS = [(name, [re.compile(p, I) for p in pats]) for name, pats in SYNONYM_GROUPS]

FORMAL_ADDRESS = re.compile(r"(?-i:\b[A-ZÄÖÜ][a-zäöüß]+en Sie\b)")
INFORMAL_ADDRESS = re.compile(r"(?-i:\b(?:du|dich|dir|dein|deine|deinen|deinem|deiner|deines)\b)")

DANGLING = re.compile(r"\b(und|oder|sowie|aber|bzw\.)\s*$", I)

ALL_RULE_IDS = {r[0] for r in RULES} | {"long-sentence", "synonym-rotation", "mixed-address",
                                        "dangling-conjunction"}

ABBREVIATIONS = {
    "z.", "b.", "d.", "h.", "u.", "a.", "bzw.", "ca.", "nr.", "vgl.", "usw.", "ggf.", "evtl.",
    "inkl.", "exkl.", "max.", "min.", "s.", "abs.", "dr.", "etc.", "o.", "ä.", "i.", "r.",
    "bspw.", "sog.", "zzgl.", "abb.", "kap.", "bd.", "str.", "tel.", "u.a.", "z.b.", "d.h.",
    "o.ä.", "i.d.r.", "z.t.", "u.u.", "v.", "e.", "mio.", "mrd.", "jh.",
}

FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
LIST_MARKER = re.compile(r"^(\s{0,3})([-*+]|\d+[.)])\s+")
HEADING = re.compile(r"^\s{0,3}#{1,6}\s+")
TABLE_SEP = re.compile(r"[\s|:\-]*-[\s|:\-]*")
INLINE_CODE = re.compile(r"`[^`\n]+`")
URL = re.compile(r"https?://\S+|www\.\S+")
HTML_COMMENT = re.compile(r"<!--.*?-->")
# Zitate in deutschen Anführungszeichen sind Erwähnung, nicht Verwendung: nicht prüfen.
GERMAN_QUOTE = re.compile(r"„[^“\n]*“|»[^«\n]*«|«[^»\n]*»")
MD_LINK_TARGET = re.compile(r"\]\([^)\s]*\)")
SENT_END = re.compile(r"[.!?…]+[\"'»«“”)]*(?=\s|$)")
WORD = re.compile(r"\S+")
HAS_ALNUM = re.compile(r"[0-9A-Za-zÄÖÜäöüß]")


def _blank(m):
    return " " * len(m.group(0))


def _mask(line):
    """Gleich lange Maske: Code wird zu Leerzeichen, eine URL zu einem Wort."""
    line = HTML_COMMENT.sub(_blank, line)
    line = INLINE_CODE.sub(_blank, line)
    line = GERMAN_QUOTE.sub(lambda m: "Z" + " " * (len(m.group(0)) - 1), line)
    line = MD_LINK_TARGET.sub(lambda m: "]" + " " * (len(m.group(0)) - 1), line)
    line = URL.sub(lambda m: "U" + " " * (len(m.group(0)) - 1), line)
    return line


class Block:
    """Zusammenhängender Text mit Zuordnung Offset -> (Zeile, Spalte)."""

    def __init__(self, kind):
        self.kind = kind  # "para", "item", "heading", "cell"
        self.text = ""
        self.spans = []  # (offset_in_text, lineno, col_in_line)
        self.last_line = None

    def add(self, piece, lineno, col):
        if self.text:
            self.text += " "
        self.spans.append((len(self.text), lineno, col))
        self.text += piece
        self.last_line = lineno

    def where(self, offset):
        cur = self.spans[0]
        for span in self.spans:
            if span[0] <= offset:
                cur = span
            else:
                break
        return cur[1], cur[2] + (offset - cur[0]) + 1


def _blocks(text):
    lines = text.split("\n")
    blocks = []
    cur = None
    fence = None
    start = 0
    if lines and lines[0].strip() == "---":
        for j in range(1, len(lines)):
            if lines[j].strip() == "---":
                start = j + 1
                break

    def close():
        nonlocal cur
        if cur is not None and cur.text.strip():
            blocks.append(cur)
        cur = None

    item_indent = None
    for idx in range(start, len(lines)):
        lineno = idx + 1
        raw = lines[idx]
        fm = FENCE.match(raw)
        if fence:
            if fm and fm.group(1)[0] == fence[0] and len(fm.group(1)) >= len(fence):
                fence = None
            continue
        if fm:
            close()
            fence = fm.group(1)
            continue
        line = _mask(raw)
        # Blockquote-Marker entfernen, Spalten beibehalten
        bq = re.match(r"^(\s*(?:>\s?)+)", line)
        if bq:
            line = " " * len(bq.group(1)) + line[len(bq.group(1)):]
        if not line.strip():
            close()
            item_indent = None
            continue
        if HEADING.match(line):
            close()
            h = Block("heading")
            m = HEADING.match(line)
            h.add(line[m.end():].rstrip(), lineno, m.end())
            blocks.append(h)
            continue
        if line.lstrip().startswith("|"):
            close()
            if TABLE_SEP.fullmatch(line.strip()):
                continue
            pos = line.index("|") + 1
            for cell in line[pos:].split("|"):
                stripped = cell.strip()
                if stripped and not re.fullmatch(r":?-{2,}:?", stripped):
                    b = Block("cell")
                    b.add(stripped, lineno, pos + cell.index(stripped))
                    blocks.append(b)
                pos += len(cell) + 1
            continue
        lm = LIST_MARKER.match(line)
        if lm:
            close()
            cur = Block("item")
            item_indent = lm.end()
            cur.add(line[lm.end():].rstrip(), lineno, lm.end())
            continue
        if cur is None:
            cur = Block("para")
        indent = len(line) - len(line.lstrip())
        if cur.kind == "item" and item_indent is not None and indent < 2 and not bq:
            close()
            cur = Block("para")
            item_indent = None
        cur.add(line.strip(), lineno, indent)
    close()
    return blocks


def _sentences(text):
    """Liefert (start, end) je Satz. Abkürzungen und Ordnungszahlen trennen nicht."""
    out = []
    start = 0
    for m in SENT_END.finditer(text):
        before = text[start:m.start() + 1]
        tokens = before.split()
        last = tokens[-1].lower() if tokens else ""
        if m.group(0).startswith(".") and (last in ABBREVIATIONS or re.fullmatch(r"\d+\.", last)
                                           or re.fullmatch(r"[a-zäöü]\.", last)):
            continue
        out.append((start, m.end()))
        start = m.end()
    if text[start:].strip():
        out.append((start, len(text)))
    return out


def count_words(text):
    return sum(1 for w in WORD.findall(text) if HAS_ALNUM.search(w))


def _finding(filename, lineno, col, rule, level, message, match):
    return {"file": filename, "line": lineno, "col": col, "rule": rule, "level": level,
            "message": message, "match": match}


def lint(text, filename="<stdin>", max_words=MAX_WORDS_DESCRIPTION, disabled=frozenset()):
    findings = []
    words_total = 0
    blocks = _blocks(text)
    first_hit = {}  # (gruppe, index) -> (block, offset, match)
    formal = informal = None

    for b in blocks:
        words_total += count_words(b.text)
        for s, e in _sentences(b.text):
            sent = b.text[s:e]
            n = count_words(sent)
            if n > max_words and b.kind != "heading":
                ln, col = b.where(s + len(sent) - len(sent.lstrip()))
                findings.append(_finding(filename, ln, col, "long-sentence", HARD,
                                         f"Satz mit {n} Wörtern (Grenze {max_words}). Teilen Sie ihn.",
                                         sent.strip()[:60]))
        for rule, level, pat, msg in RULES:
            for m in pat.finditer(b.text):
                ln, col = b.where(m.start())
                findings.append(_finding(filename, ln, col, rule, level, msg, m.group(0)))
        for gi, (_, pats) in enumerate(SYNONYM_GROUPS):
            for pi, pat in enumerate(pats):
                m = pat.search(b.text)
                if m and (gi, pi) not in first_hit:
                    first_hit[(gi, pi)] = (b, m.start(), m.group(0))
        if formal is None:
            m = FORMAL_ADDRESS.search(b.text)
            if m:
                formal = (b, m.start(), m.group(0))
        if informal is None:
            m = INFORMAL_ADDRESS.search(b.text)
            if m:
                informal = (b, m.start(), m.group(0))
        if b.kind == "item":
            m = DANGLING.search(b.text)
            if m:
                ln, col = b.where(m.start())
                findings.append(_finding(filename, ln, col, "dangling-conjunction", HARD,
                                         "Listenpunkt endet mit Konjunktion. Schreiben Sie den Punkt "
                                         "vollständig oder fassen Sie die Bedingung als Satz.", m.group(0)))

    for gi, (name, pats) in enumerate(SYNONYM_GROUPS):
        hits = sorted(((first_hit[(gi, pi)], pi) for pi in range(len(pats)) if (gi, pi) in first_hit),
                      key=lambda h: (h[0][0].where(h[0][1])))
        if len(hits) >= 2:
            (b, off, word), _ = hits[1]
            ln, col = b.where(off)
            used = ", ".join(h[0][2] for h in hits)
            findings.append(_finding(filename, ln, col, "synonym-rotation", HARD,
                                     f"Mehrere Wörter für '{name}' ({used}). Nutzen Sie ein Wort für einen Begriff.",
                                     word))
    if formal and informal:
        b, off, word = informal
        ln, col = b.where(off)
        findings.append(_finding(filename, ln, col, "mixed-address", HARD,
                                 f"'Sie' ({formal[2]}) und 'du' im selben Text. Nutzen Sie eine Anrede.", word))

    findings = [f for f in findings if f["rule"] not in disabled]
    findings.sort(key=lambda f: (f["file"], f["line"], f["col"]))
    return findings, words_total


def report(findings, words_total, as_json, hard_count, baseline):
    if as_json:
        print(json.dumps({"violations": findings, "count": len(findings), "hard_count": hard_count,
                          "baseline": baseline, "words": words_total,
                          "per_100_words": round(100 * len(findings) / words_total, 2) if words_total else 0},
                         ensure_ascii=False, indent=2))
        return
    for f in findings:
        lvl = "hart" if f["level"] == HARD else "Hinweis"
        print(f'{f["file"]}:{f["line"]}:{f["col"]}: [{f["rule"]}] ({lvl}) {f["message"]} — "{f["match"]}"')
    print(f"\n{len(findings)} Befunde ({hard_count} hart, baseline {baseline}), {words_total} Wörter.")


def _rule_list(value):
    values = {v.strip() for v in value.split(",") if v.strip()}
    unknown = values - ALL_RULE_IDS
    if unknown:
        raise argparse.ArgumentTypeError("Unbekannte Regel: " + ", ".join(sorted(unknown)))
    return values


def _non_negative_int(value):
    try:
        n = int(value)
    except ValueError:
        n = -1
    if n < 0:
        raise argparse.ArgumentTypeError("erwartet eine ganze Zahl >= 0")
    return n


def selftest():
    def rules(text, **kw):
        return [f["rule"] for f in lint(text, **kw)[0]]

    cases = [
        ("Öffnen Sie die Datei; lesen Sie Zeile 3.", "semicolon"),
        ("Das Tool bietet eine nahtlose Integration.", "marketing-adjective"),
        ("Führen Sie eine Prüfung der Datei durch.", "nominalization"),
        ("Die Prüfung der Datei erfolgt automatisch.", "nominalization"),
        ("Die Werte kommen zur Anwendung.", "nominalization"),
        ("Im Rahmen der Migration löscht das Skript alte Daten.", "officialese"),
        ("Die Datei wird vom Server gelöscht.", "passive-voice"),
        ("Die Konfiguration wird aktualisiert.", "passive-voice"),
        ("Die Datei ist vor dem Start zu prüfen.", "zu-infinitive-obligation"),
        ("Vorher ist sicherzustellen, dass der Dienst läuft.", "zu-infinitive-obligation"),
        ("Dann startet man den Dienst.", "impersonal-man"),
        ("Der Benutzer sollte das Passwort ändern.", "should-modal"),
        ("Der Job hatte die Daten gelöscht.", "compound-tense"),
        ("Das ist nicht unwahrscheinlich.", "double-negation"),
        ("Starten bzw. stoppen Sie den Dienst.", "abbreviation"),
        ("Öffnen Sie die Datenbankverbindungskonfigurationsdatei.", "long-compound"),
        ("Öffnen Sie die Server-Konfigurations-Datei-Vorlage.", "long-compound"),
        ("Prüfen Sie die Datei. Überprüfen Sie den Server.", "synonym-rotation"),
        ("Der Benutzer meldet sich an. Der Nutzer sieht die Liste.", "synonym-rotation"),
        ("Öffnen Sie die Datei. Dann speicherst du sie.", "mixed-address"),
        ("- Setzen Sie das Ziel und\n- Notieren Sie das Ergebnis.", "dangling-conjunction"),
        (" ".join(["Wort"] * 24) + ".", "long-sentence"),
    ]
    for text, expected in cases:
        got = rules(text)
        assert expected in got, (text, expected, got)

    clean = [
        # Hedges bleiben unangetastet.
        "Die Anfrage ist möglicherweise fehlgeschlagen.",
        "Der Fehler kann durch eine alte Version entstehen.",
        "Der Dienst läuft vermutlich noch.",
        "Die Ursache könnte ein falsches Datenformat sein.",
        # Abkürzungen und Ordnungszahlen trennen keine Sätze.
        "Öffnen Sie z. B. die Datei aus Schritt 3. danach.",
        # Code und URLs zählen nicht.
        "Führen Sie `eine Prüfung durchführen; erfolgt` aus.",
        "```\nDie Prüfung erfolgt; nahtlos.\n```\nStarten Sie den Dienst.",
        "Lesen Sie https://example.com/a;b für Details.",
        # Ein Wort für einen Begriff.
        "Prüfen Sie die Datei. Prüfen Sie den Server.",
        # Zitate werden nicht geprüft.
        "Schreiben Sie nicht „Die Prüfung erfolgt; nahtlos“.",
        "Die Sprache ist kontrolliert. Prüfen Sie den Text.",
        "Das Ergebnis ist nicht unbedingt korrekt.",
    ]
    for text in clean:
        got = [f for f in lint(text)[0] if f["level"] == HARD]
        assert not got, (text, got)
    for text in clean[:4]:
        assert not lint(text)[0], (text, lint(text)[0])

    assert len(_sentences("Öffnen Sie z. B. die Datei. Starten Sie den Dienst.")) == 2
    assert count_words(_mask("Starten Sie `foo bar` jetzt — sofort.")) == 4
    assert "long-sentence" not in rules(" ".join(["Wort"] * 20) + ".", max_words=23)
    assert "long-sentence" in rules(" ".join(["Wort"] * 20) + ".", max_words=MAX_WORDS_INSTRUCTION)
    assert not rules("Die Datei wird vom Server gelöscht.", disabled={"passive-voice"})
    f = lint("Text.\n\nDie Prüfung erfolgt automatisch.")[0][0]
    assert (f["line"], f["col"]) == (3, 5), f
    t = lint("| Spalte | Text |\n|---|---|\n| a | Das ist innovativ. |")[0]
    assert t and t[0]["line"] == 3 and t[0]["rule"] == "marketing-adjective", t
    print("selftest ok")
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description="Linter für vereinfachtes technisches Deutsch (ASD-STE100-Adaptation)")
    parser.add_argument("paths", nargs="*", metavar="FILE")
    parser.add_argument("--json", action="store_true", help="Befunde als JSON ausgeben")
    parser.add_argument("--baseline", type=_non_negative_int, default=0, metavar="N",
                        help="erst bei mehr als N harten Befunden fehlschlagen (Standard 0)")
    parser.add_argument("--disable", type=_rule_list, action="append", default=[], metavar="IDS",
                        help="Regeln abschalten, kommagetrennt")
    parser.add_argument("--max-words", type=_non_negative_int, default=MAX_WORDS_DESCRIPTION, metavar="N",
                        help=f"Wortgrenze je Satz (Standard {MAX_WORDS_DESCRIPTION}, für Anweisungen {MAX_WORDS_INSTRUCTION})")
    parser.add_argument("--selftest", action="store_true", help="eingebaute Tests ausführen")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    disabled = set().union(*args.disable) if args.disable else set()
    findings, words = [], 0
    sources = args.paths or ["-"]
    for path in sources:
        try:
            text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
        except OSError as e:
            print(f"Fehler: {e}", file=sys.stderr)
            return 2
        f, w = lint(text, "<stdin>" if path == "-" else path, args.max_words, disabled)
        findings += f
        words += w
    hard = sum(1 for f in findings if f["level"] == HARD)
    report(findings, words, args.json, hard, args.baseline)
    return 1 if hard > args.baseline else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
