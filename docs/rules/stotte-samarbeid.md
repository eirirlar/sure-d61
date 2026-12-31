# Working with `../stotte`

`../stotte` is a separate project with its own Claude session. It allocates costs and hours to the grants and builds the project accounts. This repo writes what is addressed to the funder and the auditor. The user is the link between the two sessions and pastes messages between them, so every message costs the user time.

Set by Eirik on 2026-12-31, after the ENOVA2 final report, where wording changes in the accounts were sent to `../stotte` one message at a time.

## Who owns what

| `../stotte` | This repo |
|---|---|
| Which costs and hours go on which grant | Every text addressed to the funder or the auditor: the final report, the web form, the cover document of an auditor package |
| Figures, sums, rounding, rates, public support and ceilings | What the hours were used for and what each voucher was bought for (the lists under `stotte/aktivitet/`) |
| The structure of the accounts: parts, tables, columns, the spreadsheet in the funder's layout | The wording of the running text in the accounts: status sentences, explanations, how a matter is put to Enova |
| The controls it prints when the accounts are made | Layout, PDF and the assembly of the package |
| The funder's rules as they bear on the figures | How the case is angled for the reader, within what is true and not misleading |

`../stotte` delivers the accounts as a draft. This repo fine-tunes the words. The spreadsheet is copied unchanged.

## What goes back to `../stotte`, and what does not

Send a message to `../stotte` only for what this repo cannot settle itself:

- a figure, a sum, a rate, a rounding rule or a control;
- which costs are in the accounts, and on which cost post, period or activity they stand;
- a table, a column or a part that is missing or wrongly built;
- a text that also stands in the spreadsheet (activity texts and voucher descriptions come from the lists here: change the list and ask for a new import).

Do not send a message for the wording of running text in the accounts. Change it here:

- `stotte/tilpasning/<project>_prosjektregnskap.json` lists replacements of running text, each with the text as it stands, the text as it shall stand and the reason. The package build applies them before the PDF is made (ENOVA2: `scripts/build_enova2_revisorpakke.py`).
- A replacement may not touch a table row. Figures are never changed here.
- A replacement that no longer finds its text is reported by the build. Then `../stotte` has changed the sentence: read the new one and decide again.
- The running text of the ENOVA2 accounts is only in the Markdown file, not in the spreadsheet (checked 2026-12-31), so a replacement here leaves the two in agreement. Check this again for another scheme before relying on it.

## Before the first message

Read what `../stotte` already holds before asking or deciding: its hand-over file for the project, the funder's own templates and procedures under `background/laws/funders/`, and `docs/auditor/` on what an auditor package holds and how the roles of its documents differ (the accounts hold every amount; the cover document holds none). On ENOVA2 the template for the final report and the split of roles were found late, and both cost a round of corrections.

## When a message is needed

- One message says what `../stotte` shall do now, as a numbered list, and which decisions of the user apply. It does not repeat figures that stand in the files.
- Collect what belongs together into one message. Do not send a second message for something that could have been in the first.
- This repo reads `../stotte` and writes nothing there.
