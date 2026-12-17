# PrivacyLens

BRAC University · CSE772 Secure Programming · 17 December 2026

[Seven-page report](docs/PrivacyLens-Report.pdf) · [A1 poster](docs/PrivacyLens-Poster.pdf) · [Evidence ledger](results/decisions.csv) · [One-app JSON](results/com.lemon.lvoverseas.json)

How often does a privacy policy describe the data collection and sharing listed on Google Play? In this purposive sample of five apps, 39 of 54 entries had support (72.2%). Eight practices could not be located and seven remained unclear. No explicit denial met the direct conflict rule. This study measures document agreement. It cannot verify runtime behavior.

| App | BD rank | Supported | Not located | Unclear |
|---|---:|---:|---:|---:|
| WhatsApp | 3 | 12 | 1 | 1 |
| imo | 6 | 6 | 0 | 0 |
| CapCut | 7 | 11 | 1 | 4 |
| ShareKaro | 12 | 1 | 6 | 1 |
| Telegram | 20 | 9 | 0 | 1 |

## Offline demonstration

Run from the repository root using Python 3.12. No third-party packages are needed for these commands.

    python analyze.py
    python demo.py
    python demo.py --json
    python demo.py com.sharekaro.app

Start with CapCut. Open the JSON and show metadata, permissions, policy URL, hash, security practices and the 14 data categories. Under App activity compare the collection of interactions with the sharing of installed apps. The second is the sole sharing entry across these labels. S23 and S57–59 locate nearby policy passages. They leave the transfer of an installed-app list unsupported. Show the distinction between an absent description and an explicit denial.

## Evidence and logs

- The 13-41 run holds the 20-app chart, raw labels, selected permissions, metadata and UTC event log. The 13-23 run and pilot.csv preserve the earlier pilot with its own coding scheme.
- results/decisions.csv has one reviewed row per package, action and subtype. C means supported, L means not located, U means unclear and D means direct conflict. The denominator includes U. results/context.csv records nine separate reverse checks. No prevalence estimate is calculated from these selected examples.
- analyze.py verifies coverage and joins reviewed decisions to the frozen run. It regenerates results/summary.csv, five structured app files and docs/ledger.tex. Counts in narrative text and graphics should be reviewed manually if decisions change.
- Full third-party policy texts and candidate excerpts remain local. The repository retains source links, hashes, sentence references and paraphrases. See logs/PROJECT.md for limitations, errors and development history.

## Fresh collection and tests

Use Node 24 and Python 3.12 in a virtual environment. Activate it before running the commands. The Python dependencies are only needed for collection, screening and full tests.

    npm ci
    python -m pip install -r requirements.txt
    python -m unittest discover -s tests -v
    node collect.mjs 20

Use the new timestamped folder printed by the collector in place of RUN below. Check the chart first. metadata.py selects ranks 3, 6, 7, 12 and 20, which can change between runs.

    python policies.py runs/RUN
    python metadata.py runs/RUN
    python review.py runs/RUN

Inspect events.jsonl for blocked pages, missing labels and extraction errors. review.csv contains candidates for human review. Check feature scope, actors, negation, recipients and dates. Compare hashes before citing old sentence numbers. Preserve the original run and create a separate decision file for any new snapshot. The frozen analysis deliberately does not apply old decisions to new apps.

## Build the documents

From docs, compile PrivacyLens-Report.tex and PrivacyLens-Poster.tex twice each with pdfLaTeX in a recent TeX Live installation. Keep team.tex, style.tex, ledger.tex and figures together. The vector figures are embedded and require no downloaded images.
