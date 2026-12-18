# PrivacyLens

Android Privacy Discrepancy Analysis · CSE772 Secure Programming · BRAC University

[Report](docs/PrivacyLens-Report.pdf) · [Poster](docs/PrivacyLens-Poster.pdf) · [Review data](results/decisions.csv)

We compared Google Play Data Safety labels with the privacy policies of five apps from the Bangladesh Top Free chart on 17 December 2026. Each entry represents one data type that an app declares it collects or shares.

## Results

The policies described **39 of 54 entries (72.2%)**. We could not find a specific description for eight entries. Seven others were ambiguous. No policy explicitly denied a listed practice under the same conditions.

| App | Chart rank | Supported | Not located | Unclear |
|---|---:|---:|---:|---:|
| WhatsApp | 3 | 12 | 1 | 1 |
| imo | 6 | 6 | 0 | 0 |
| CapCut | 7 | 11 | 1 | 4 |
| ShareKaro | 12 | 1 | 6 | 1 |
| Telegram | 20 | 9 | 0 | 1 |
| **Total** | | **39** | **8** | **7** |

ShareKaro accounted for six of the eight missing descriptions. Its label lists approximate and precise location, while its policy describes network type and device identifiers without explaining either location practice.

The study covers 53 collection entries and one sharing entry. It measures agreement between documents. We did not test app behavior.

## Reproduce the results

The saved dataset runs offline with Python 3.12 and the standard library.

```sh
python analyze.py
python demo.py --json
```

`analyze.py` matches the recorded decisions to the [saved labels](runs/2026-12-17T13-41-12-102Z) and rebuilds the [summary](results/summary.csv), app records and report appendix. `demo.py` displays [CapCut](results/com.lemon.lvoverseas.json) by default and accepts a package ID.

[Collection and tests](docs/methods.md) · [Study log](logs/PROJECT.md)
