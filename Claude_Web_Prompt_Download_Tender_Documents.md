# Prompt for Claude (browser): download the tender documents for 5 DTVP leads

Use Claude in Chrome (or the built-in browser). Before you start:
- Log in to DTVP in that browser yourself. Do not type passwords into the chat.
- Set the browser's download folder to E:\SRW\potential tenders\_downloads (create it first), or move the files afterwards.
- Copy everything below the line into Claude.

---

## Task

I am Mufaddal Kapasi at SRW Solarenergie GmbH (Wels, Austria). I explicitly authorise you to download the public tender documents for exactly the five tenders listed below, and nothing else. For each tender, find the documents section, download all documents (use a "download all" or ZIP option if it exists), and report what you got.

## Tenders

| # | Tender | Buyer | DTVP ID (pid) | Platform |
|---|---|---|---|---|
| 1 | Lieferung, Montage und Inbetriebnahme BESS, 16 MW / ~45 MWh | SWN Stadtwerke Neumünster | 2652691 | subreport (ELViS), E74335345 |
| 2 | EPC netzgekoppeltes BESS, SWS_2026_011, 10–12.5 MW | Energiespeicher Soltau I GmbH | 2652537 | deutsche-evergabe.de |
| 3 | 2026-SWLB-BESS, Vergabe-Nr. 7109188 (Kugelberg), 3 lots | Stadtwerke Ludwigsburg-Kornwestheim | 2660690 | evergabe.de |
| 4 | 2026-SWLB-BESS, Vergabe-Nr. 7109185 (Kläranlage Eglosheim), 3 lots | Stadtwerke Ludwigsburg-Kornwestheim | 2660564 | evergabe.de |
| 5 | EPC BESS incl. NSHV connection, SWS_2026_012, 2.5 MW | Solar und Speicher Soltau I GmbH | 2656492 | deutsche-evergabe.de |

Find each notice on DTVP by its ID or title, then follow its link to the external platform if the documents are there. Use the folder names below.

| # | Folder name |
|---|---|
| 1 | Neumuenster_SWN_16MW |
| 2 | Soltau_SWS_2026_011 |
| 3 | Ludwigsburg_Kugelberg_7109188 |
| 4 | Ludwigsburg_Eglosheim_7109185 |
| 5 | Soltau_SWS_2026_012 |

## For each tender

1. Save the notice page as a PDF.
2. Download all documents, including addenda, Q&A / "Bieterfragen" and forms. Do not skip anything.
3. List every file: name, size, and the date shown on the platform.
4. Record the deadline, the question deadline, and any addendum with its date. For Ludwigsburg, check the exact bid deadline: the notice text says 15.12.2026, 11:00, but the DTVP field shows 01:00.
5. Rename nothing. Keep the original file names.

## Rules

- Download only the five tenders above. Do not open other tenders' documents.
- If a platform needs me to register, create an account, accept terms, or log in, stop and tell me. Do not create accounts, accept terms or enter passwords.
- If you see a robot check or CAPTCHA, stop and tell me. Do not try to get around it.
- Do not click "participate" (Jetzt teilnehmen), "submit" or "send", do not send messages to buyers, and do not change any account data.
- Do not download the Thüga THA-2026-BESS documents; they are behind "Jetzt teilnehmen" and I will decide on that myself.
- If a file is larger than 100 MB, ask me before downloading it.
- If something fails, say exactly which page or file, and continue with the next tender.

## Output

1. A table per tender: file name, size, date, downloaded yes/no.
2. Deadlines and addenda found.
3. A list of anything missing or blocked, with the reason.
4. Where the files were saved on my computer.
