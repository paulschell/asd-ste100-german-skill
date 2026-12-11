# asd-ste100-german-skill: Simplified Technical German for agent output

[Deutsch](README.de.md)

A Claude Code skill that rewrites dense, ambiguous German into short, clear, single-meaning German. It applies the principles of [ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/). It is a German port of [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill).

> **ASD-STE100 defines English only.** There is no official German STE standard. The German rules in this repo are an adaptation, not an official standard. For certified STE documentation, use the real standard.

## What is different in German

German has sources of ambiguity that English does not have. This port does not translate the English rules. It replaces them where German works differently.

| English rule | German rule |
|---|---|
| ≤20 / ≤25 words per sentence | ≤18 / ≤23 words. The factor 0.93 comes from the Europarl v7 German-English corpus (44,548,491 German words, 47,818,827 English words). |
| Noun clusters ≤3 words | Compound words with ≤3 parts ("Datenbankverbindungskonfigurationsdatei" is one word with 5 parts) |
| No phrasal verbs | Keep the verb bracket (Satzklammer) short |
| No present perfect | The German Perfekt is the normal past tense and stays allowed. Avoid Plusquamperfekt and Futur II. |
| Verb, not noun (Rule 3.7) | No Nominalstil with support verbs: "eine Prüfung durchführen", "die Installation erfolgt" |
| – | No officialese (Papierdeutsch): "im Rahmen", "seitens", "bezüglich" |
| – | Make "sollte" (must? recommended? expected?) and "ist zu …" explicit |
| – | One form of address per text ("Sie", "du" or infinitive) |
| Keep hedges | Same, with a German hedge list: "kann", "möglicherweise", "vermutlich" are never removed |

## Example

| Before | After |
|---|---|
| „Bei der Verarbeitung Ihrer Anfrage ist möglicherweise ein Fehler aufgetreten, der eventuell auf eine Abweichung im erwarteten Datenformat zurückzuführen ist, welche durch eine veraltete Client-Version verursacht worden sein könnte.“ | „Ihre Anfrage ist möglicherweise fehlgeschlagen. Die Ursache ist vielleicht ein Datenformat, das der Server nicht erwartet. Eine alte Version des Clients kann diesen Unterschied verursachen. Prüfen Sie die Version Ihres Clients.“ |

More examples: [`examples/vorher-nachher.md`](examples/vorher-nachher.md). Rules and sources: [`references/schreibregeln.md`](references/schreibregeln.md).

## Installation

```bash
npx skills add paulschell/asd-ste100-german-skill
```

Or copy the repo to `~/.claude/skills/asd-ste100-de/`. The repo also has a `.claude-plugin/plugin.json` manifest.

## Linter

`scripts/ste-lint-de.py` checks structural rules. It uses only the Python standard library.

```bash
python3 scripts/ste-lint-de.py --selftest
python3 scripts/ste-lint-de.py README.de.md
printf '%s\n' 'Führen Sie eine Prüfung der Datei durch.' | python3 scripts/ste-lint-de.py
python3 scripts/ste-lint-de.py --json --baseline 3 --disable passive-voice FILE
python3 scripts/ste-lint-de.py --max-words 18 anleitung.md   # cap for procedures
```

| Level | Rules |
|---|---|
| Hard (exit 1) | `semicolon`, `long-sentence`, `marketing-adjective`, `nominalization`, `officialese`, `synonym-rotation`, `mixed-address`, `dangling-conjunction` |
| Advisory | `passive-voice`, `impersonal-man`, `should-modal`, `zu-infinitive-obligation`, `compound-tense`, `double-negation`, `abbreviation`, `long-compound` |

The linter never reports hedges. It does not check text in code, in URLs or in German quotation marks („…“, »…«). It does not check the verb bracket or whether a rewrite keeps the meaning. Compound detection is a heuristic: words with 22 or more letters, or hyphen chains with 4 or more parts.

## License

MIT. Based on [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) by Dustin Yuchen Teng (MIT). The ASD-STE100 dictionary is not in this repo, because ASD does not permit redistribution.
