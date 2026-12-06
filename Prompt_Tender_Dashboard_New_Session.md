# Prompt for the new session: SRW tender dashboard

Copy everything below the line into a new session (folders E:\SRW and its subfolders connected).

---

## Task

Build an interactive, visually appealing **tender dashboard** for SRW Solarenergie GmbH (Wels, Austria). It must present every BESS tender we are analysing, clearly, thoroughly and in an organised way, with full information, diagrams and references to the source documents. It is used internally (Georg Hetzmannseder, Mufaddal Kapasi) and, in a reduced version, shared with potential partners.

The dashboard is about the **tenders themselves**. Every tender is shown in full, whether or not it suits us. Replus Engitech appears only as **one potential partner among others**, never as the centre of the dashboard.

## Do not re-ask what is settled

The structure below was agreed in the previous session. Start work. Ask a question only if a source document contradicts another or a fact cannot be found.

## Tenders to include (verify every date and number from the documents, not from this list)

| Tender | Folder | Existing analysis |
|---|---|---|
| SWN Neumünster BESS 16 MW / about 45 MWh (stage-1 application, then bid) | E:\SRW\potential tenders\Neumuenster_SWN_16MW | SRW_Tender_Report_Neumuenster_BESS_16MW_for_Georg_4Dec2026 (EN) and the _Ausschreibungsbericht_ (DE) |
| Soltau SWS_2026_012, 2.5 MW (Brock), open procedure | ...\Soltau_SWS_2026_012 | SRW_Tender_Report_Soltau_SWS_2026_012_2.5MW_4Dec2026 |
| Soltau SWS_2026_011, 10 / 12.5 MW, open procedure | ...\Soltau_SWS_2026_011 | SRW_Tender_Report_Soltau_SWS_2026_011_10-12.5MW_4Dec2026 |
| Ludwigsburg: Kugelberg 4 MW / 7.5 MWh and Eglosheim 1 MW / 3 MWh (two sites, one tab) | ...\Ludwigsburg_Kugelberg_7109188 and ...\Ludwigsburg_Eglosheim_7109185 | SRW_Tender_Report_Ludwigsburg_BESS_for_Georg_4Dec2026 (EN) and DE version |
| Thüga THA-2026-BESS prequalification (framework for about 100 companies) | ...\Thuega_THA-2026-BESS | SRW_Tender_Report_Thuega_THA-2026-BESS_Prequalification_4Dec2026 (EN) and DE version |
| Ukraine, Ukrhydroenergo UHE-IPSR-DSI-1 (4 lots, World Bank financed). Build this one last. | E:\SRW\ukraine bess projects (bid docs final, clarification documents, KIEP UKRAINE, the tender analysis docx and the partner briefs) | SRW_Ukraine_BESS_Tender_Analysis, partner brief v3, and Addenda 3 to 6 and Clarifications 3 to 7 in "clarification documents" |

Also read the DTVP scan notes in E:\SRW\potential tenders (the .md and .xlsx files from 2 and 3 December). Always read the source tender documents to check the reports. The reports are a starting point, not the final authority.

## Structure

- **Overview tab:** one table of all tenders (buyer, size, procedure, deadline with live countdown, status, main blocker), sorted by deadline, plus one timeline of all deadlines.
- **One main tab per tender**, each with the same **sub-tabs**:
  1. Summary: one screen with verdict, key dates and main blockers.
  2. Scope and technical: what is built, technical requirements, site plans and diagrams.
  3. Qualification: eligibility, references, financial and insurance requirements, each with a status light (met, unknown, needs partner, not met).
  4. Evaluation: award criteria and weights.
  5. Contract and guarantees: payment, guarantees, damages, liability, warranty, other clauses.
  6. Timeline: all dates (questions, application, bid, validity, commissioning).
  7. Partners: roles needed (battery supplier, EPC, civil works, design, reference holder), and potential partners. Replus is one option; leave other options as placeholders.
  8. Risks and questions: risks, inconsistencies in the documents, open questions for the buyer.
  9. Documents: the list of source documents with their names and what each contains.
- A **print / full view** per tender showing all sub-tabs on one page.
- A **search box** across the whole dashboard.

## Diagrams

- **From the tender documents** (crop them cleanly and label the source): site plans and layouts (Neumünster Bismarckstraße Rev 06, the Soltau site plans, the Ludwigsburg Lageplan for both sites, the Ukraine Annex 6 site configurations), and single-line diagrams (for example the Soltau 2.5 MW SLD). Check the existing cropped images first.
- **Drawn by us:** process flows (such as Neumünster stage 1 and stage 2, and the Thüga prequalification route), a timeline per tender, payment and guarantee flows, the partner structure, and award-criteria bar charts. Mark them as "SRW illustration".

## Content rules

- Use only facts from the documents. Never invent data. Where something is not stated, write "not stated". Where something is unclear or two documents conflict, show both.
- **Every fact carries a source reference**: document name and clause or page.
- Mark clearly what is a buyer fact, what is our own calculation, and what is our assessment.
- Show a "last checked" date per tender and flag that deadlines change with addenda. Note platform time versus DTVP time where they differ.
- Our assessment (fit, go/no-go, strategy, anything about Replus's weaknesses, fees or internal discussion) goes in its own section.

## Two versions from one data set

- **Internal:** everything.
- **Partner:** tender facts and the roles we want filled, without our assessment, Replus-specific notes, fees or strategy, and without local file links. Provide a switch or a second file. Remind me to check platform terms and NDAs before sharing.

## Language and format

- English first. Add a German toggle later if I ask.
- One self-contained HTML page (inline CSS and JS, embedded images) that works when emailed. Keep the tender content in a separate structured data file (JSON), so that updating a deadline after an addendum means changing one entry.
- Clean, modern, readable design: clear typography, status colours, cards, no clutter.
- If the Artifact tool is available, also publish it as a persistent page so I can reopen and share it by link.

## Build order

1. Overview plus **Neumünster** and **Soltau 2.5 MW** in full, to confirm the layout (decisions on these are due this week). Stop and show me.
2. Then Soltau 10 / 12.5 MW, Ludwigsburg and Thüga.
3. Then Ukraine, including the changes in Addenda 3 to 6 and Clarifications 3 to 7 (guarantee period, insurance amounts, pricing layout, deadline).
4. Then the partner version.

## Delivery and checks

Save to E:\SRW\potential tenders\Dashboard\. Take screenshots of every tab and fix layout problems. Before finishing, check every deadline, number and requirement against its source document and list anything unverified. Keep the final message to one or two sentences plus the file links.

## Background

- Mufaddal Kapasi is Business Development and Procurement Manager at SRW Solarenergie GmbH; the reports go to Georg Hetzmannseder in English and German.
- SRW would act as EPC lead or partner; potential battery suppliers include Replus Engitech (India) and others in the folders under E:\SRW\battery storage\india battery suppliers. No partner is confirmed for any tender.
