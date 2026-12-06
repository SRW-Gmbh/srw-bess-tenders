# Prompt for Claude (browser): download the Ludwigsburg tender documents, one file at a time

Use Claude in Chrome (or the built-in browser). Before you start:
- Set the browser's download folder to E:\SRW\potential tenders (or note where files are saved).
- If you are logged in to evergabe.de, that is fine. Do not type passwords into the chat.
- Copy everything below the line into Claude.

---

## Task

I am Mufaddal Kapasi at SRW Solarenergie GmbH (Wels, Austria). I explicitly authorise you to download the public tender documents for exactly these two tenders on evergabe.de, and nothing else:

| Tender | Buyer | Vergabe-Nr. | evergabe.de no. |
|---|---|---|---|
| 2026-SWLB-BESS, Kugelberg (Lot 2 = battery storage; 3 lots) | Stadtwerke Ludwigsburg-Kornwestheim GmbH | 7109188 | 3489285 |
| 2026-SWLB-BESS, Kläranlage Eglosheim (3 lots) | Stadtwerke Ludwigsburg-Kornwestheim GmbH | 7109185 | 3489256 |

An earlier attempt failed, so please download **one file at a time**: click one file, wait until the download has finished, check it, and only then go to the next. Do not start several downloads at once.

## Steps

1. Find each tender on evergabe.de (search by the Vergabe-Nr. or the evergabe.de number) or via its link on DTVP.
2. Open the document list with "Vergabeunterlagen ansehen".
3. Download these files for **Kugelberg**:
   - 20261127_26-2718_SWLB_-BESS-Kugelberg_Bewertungsmatrix.pdf
   - 27112026_26-2718_SWLB_-BESS-Kugelberg_Blockschema.pdf
   - 27112026_26-2655_BESS-SWLB-Kugelberg_LVZ.pdf
   - 27112026_26-2718_SWLB_-BESS-Kugelberg_Lageplan.pdf
   - 27112026_26-2718_SWLB_-BESS-Kugelberg_SLD.pdf
   - 27112026_26-2655_BESS-SWLB-Kugelberg_LVZ.x83
   - ANLAGE_01_Einkaufsbedingungen-Stand-2025_09.pdf
4. Download these files for **Eglosheim**:
   - 09112026_26-2655_SWLB_-BESS-Eglosheim_Bewertungsmatrix.pdf
   - 09112026_26-2655_SWLB_-BESS-Eglosheim_SLD.pdf
   - 27112026_26-2655_SWLB_-BESS-Eglosheim_Blockschema.pdf
   - 27112026_26-2655_BESS-SWLB-Eglosheim_LVZ.pdf
   - 27112026_26-2655_BESS-SWLB-Eglosheim_LVZ.x83
   - 14102026_26-2655_SWLB_-BESS-Eglosheim-Lageplan.pdf (about 2 MB)
   - ANLAGE_01_Einkaufsbedingungen-Stand-2025_09.pdf
5. If the document list shows any file that is not in my list, or a newer version, or a message or amendment ("Änderung", "Mitteilung", "Bieterinformation"), tell me and download it too, as it is part of the same tender.
6. Note for each tender: the exact bid submission deadline with time (the notice text says 15.12.2026, 11:00), the deadline for bidder questions, and the opening date.
7. Save each tender's notice page as a PDF.
8. If the same file name is saved twice, keep both and tell me.

## Rules

- Download only the files of these two tenders.
- Do not click "teilnehmen" / participate, do not submit anything, do not send messages to the buyer, do not accept terms, and do not create accounts or change account data.
- If a login, robot check or CAPTCHA appears that you cannot pass normally, stop and tell me. Do not try to get around it.
- If a file fails to download, retry it once. If it still fails, say which file and move on.

## Output

1. A table per tender: file name, size, downloaded yes/no.
2. Deadlines and question deadlines found, and any amendments.
3. The list of missing or failed files, with the reason.
4. Where the files were saved.
