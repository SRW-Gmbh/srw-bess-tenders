# SRW BESS tender dashboard

Dashboard of the BESS tenders SRW Solarenergie GmbH is analysing, with the source documents in this repository.

**Open the dashboard:** the GitHub Pages link of this repository (Settings → Pages), or `index.html`.
Every source chip and every file name in the dashboard opens the document in this repository.
The dashboard opens in German; the **DE | EN** switch in the header changes the language (the choice is remembered in the browser).

## Tenders

| Folder | Tender |
|---|---|
| `Neumuenster_SWN_16MW` | SWN Stadtwerke Neumünster, BESS 16 MW / approx. 45 MWh (stage 1) |
| `Soltau_SWS_2026_012` | Solar und Speicher Soltau I, 2.5 MW (Brock) |
| `Soltau_SWS_2026_011` | Energiespeicher Soltau I, 10 / 12.5 MW |
| `Ludwigsburg_Kugelberg_7109188`, `Ludwigsburg_Eglosheim_7109185` | Stadtwerke Ludwigsburg-Kornwestheim, two sites |
| `Thuega_THA-2026-BESS` | Thüga prequalification system |

## Updating after an addendum

1. Edit `Dashboard/tenders.json` on GitHub (pencil icon) – for example the `deadline`, `deadline_label` and the `timeline` entry of a tender.
2. Commit. The workflow in `.github/workflows/pages.yml` rebuilds `index.html` and republishes the site within a few minutes.
3. Put any new buyer document into the tender's folder and add it to that tender's `docs` list in `tenders.json`.
4. German text: `tenders.json` is the English master. `Dashboard/de.json` holds the German text for each English text
   (`Dashboard/ui_de.json` for buttons and labels). When you change or add an English text, add the same text with its
   German version to `de.json`. The build stops and lists the text if a German version is missing or if any number
   differs between the English and the German text.

Locally: `python Dashboard/build.py --site` writes `index.html`; `python Dashboard/build.py` writes the internal file in `Dashboard/`.

Times are German local time. Deadlines change with addenda – always check the buyer platform.
