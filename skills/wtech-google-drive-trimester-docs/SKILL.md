---
name: wtech-google-drive-trimester-docs
description: Organize a quarterly (trimester) accounting folder in Google Drive - rename documents to the pattern of previous trimesters, trash duplicates, sort into adm / carte credit / depenses / ventes, and report which monthly documents are missing and where to find them. Use when asked to "organize my trimester folder", "organize docs trim", "rename the invoices in my Drive", "what is missing for the accountant this quarter", or when given a "Docs Trim NN-YYYY" Drive link.
---

# Trimester accounting documents (Google Drive)

Turns a flat folder of downloaded invoices into the same layout as earlier trimesters, then says what is still missing.

Folder IDs, recurring vendors and account details are private: read them from the user's memory (`drive_trimester_docs`) or ask for the links. **Never write them in this file, this repo is public.**

## 1. Inventory

- List the target folder and the previous trimesters with the Drive connector (`parentId = '<id>'`, or `'<id>' in ancestors` for whole trees). Set `excludeContentSnippets`.
- The first page often returns only 5 files. Always follow `nextPageToken`; an empty listing is never assumed.
- Reduce each file to id, name, size and parent with `jq`.
- The **most recent** trimester sets the naming style; older ones differ.

## 2. Work out the names

Read every file whose name does not state vendor and date. Take the vendor, number and **issue date** from the content, not from the upload date.

| Type | Pattern |
|---|---|
| Invoice | `Vendor [number] DD-MM-YY.pdf` |
| Monthly subscription without a useful number | `Vendor Storage MM-YY.pdf` |
| Accountant invoice | `ACCOUNTANT number - COMPANY - SUBJECT PERIOD.pdf` |
| Receipt | `Parking/Lunch/Restaurant/Utilites DD-MM-YY.pdf` |
| Reminder | `Vendor Rappel subject DD-MM-YY.pdf` |
| Sales invoice | unchanged (`INV-YYYYMM.pdf`) |

Names already in the pattern stay as they are.

## 3. Duplicates

Same document number and same byte size, confirmed by content. A similar name is not enough: two invoices from one vendor on one day can both be real, and a reminder is not a copy of its invoice. Keep the better-named copy and move the other to trash (recoverable for 30 days). Never delete permanently.

## 4. Apply

The Drive connector can create folders but usually cannot rename, move or trash files it did not create (`canEdit: false`). Create missing subfolders with it, then make the other changes in the user's signed-in Chrome.

1. Open the folder in list view, sort by **name**, and load `scripts/drive-ui.js` into the page.
2. Rename with `renameById(id, oldName, newName)`, about 10 per call. Every result must be `OK`.
3. Trash: `selectIds([...])`, check that `selectedIds()` is exactly the intended set, then click the trash icon.
4. Move: `loadAll()`, `selectIds`, check, `cmd+x`, open the subfolder by double click (a page reload loses the clipboard), `cmd+v`, wait for the toast.

Never click rows by coordinates taken from an earlier screenshot: the list re-sorts after a rename.

Subfolders: `ventes` = sales invoices; `carte credit` = card statements; `adm` = payslips, VAT returns, company filings; `depenses` = everything else, including reminders and accountant invoices.

## 5. Missing documents

Expect 3 of each monthly document. Build the recurring list from the previous trimesters, then compare by the month each document **covers** (health insurance is billed a month ahead, usage invoices a month behind). Separate:

- **Missing**: should exist by now. Search Gmail and the rest of Drive and give a link when found.
- **Not issued yet**: for example the last month's sales invoice, usage invoice or card statement.
- **Quarterly, once**: the VAT return and its accountant invoice, for the previous quarter.
- Invoices mentioned inside other documents (a reminder lists the invoices it is about).

Do not download or upload the missing files unless the user asks.

## 6. Verify and report

Re-list the folders and check the counts: files before = files after + trashed. Report renames and duplicates briefly, then the missing table. Point out unpaid reminders with amount and due date; never pay anything.
