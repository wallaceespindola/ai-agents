---
name: wtech-google-drive-trimester-docs
description: Organize a quarterly (trimester) accounting folder in Google Drive - rename documents to the pattern of previous trimesters, trash duplicates, sort into adm / carte credit / depenses / ventes, report which monthly documents are missing (3 per vendor, one per month), and upload the invoices of non-Belgian suppliers to the Falco desktop app. Use when asked to "organize my trimester folder", "organize docs trim", "rename the invoices in my Drive", "what is missing for the accountant this quarter", "upload the foreign invoices to Falco", or when given a "Docs Trim NN-YYYY" Drive link.
---

# Trimester accounting documents (Google Drive)

Turns a flat folder of downloaded invoices into the same layout as earlier trimesters, then says what is still missing.

Folder IDs, recurring vendors and account details are private: read them from the user's memory (`drive_trimester_docs`) or ask for the links. **Never write them in this file, this repo is public.**

## 1. Inventory

- Read the trimester from the folder name (`Docs Trim NN-YYYY`) and state its three months before anything else.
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
| Card statement | `Mastercard Releve DD-MM-YY.pdf` (statement date) |
| Sales invoice | unchanged (`INV-YYYYMM.pdf`) |

Names already in the pattern stay as they are.

## 3. Duplicates

Same document number and same byte size, confirmed by content. A similar name is not enough: two invoices from one vendor on one day can both be real, and a reminder is not a copy of its invoice. Files in the root are often originals of invoices already filed under a better name, so compare number and size with the subfolders before filing them. Keep the better-named copy and move the other to trash (recoverable for 30 days). Never delete permanently.

Run the check three ways: SHA-256 for local files (browsers save repeats as `name (1).pdf`), equal byte size plus document number across the whole Drive tree, and equal date plus amount in the Falco list (one invoice can be booked twice, from a PDF and from Peppol). Equal size alone is common for generated PDFs of one vendor: read both before calling it a duplicate. A marketplace receipt and the seller's VAT invoice for the same order line are one purchase: file the VAT invoice only.

## 4. Apply

The Drive connector can create folders but usually cannot rename, move or trash files it did not create (`canEdit: false`). Create missing subfolders with it, then make the other changes in the user's signed-in Chrome.

1. Open the folder in list view, sort by **name**, and load `scripts/drive-ui.js` into the page.
2. Rename with `renameById(id, oldName, newName)`, about 10 per call. Every result must be `OK`.
3. Trash: `selectIds([...])`, check that `selectedIds()` is exactly the intended set, then click the trash icon.
4. Move: `loadAll()`, `selectIds`, check, `cmd+x`, open the subfolder by double click (a page reload loses the clipboard), `cmd+v`, wait for the toast. If the files are still in the root after a reload, the paste was ignored: drag each row onto the folder row instead (`left_click_drag`), one at a time from the bottom up, and wait for the "moved" toast.

Never click rows by coordinates taken from an earlier screenshot: the list re-sorts after a rename.

Subfolders: `ventes` = sales invoices; `carte credit` = card statements; `adm` = payslips, VAT returns, company filings; `depenses` = everything else, including reminders and accountant invoices.

## 5. Missing documents

**The folder name says which trimester it is**: `Docs Trim NN-YYYY` = trimester NN of year YYYY. Read it from there, never from today's date, and do not ask. It covers three months by **document date**: `01` = Jan-Mar, `02` = Apr-Jun, `03` = Jul-Sep, `04` = Oct-Dec (ends 31/12). **Every recurring invoice must exist 3 times, once per month.** Always do this check, also on an "update" run:

1. List the recurring vendors: every vendor in the previous trimester's folder plus every vendor in this one.
2. Build a vendor x month table from the file names, across `depenses`, `adm`, `carte credit`, `ventes` **and the folder root** (files dropped there later still count, and still need filing).
3. Every empty cell needs an explanation, not a guess. Search Gmail for the vendor in that month, under its legal name too (a brand often invoices as another company). Pay-per-use vendors (top-ups, parking apps, CI minutes) can really have no invoice for a month: confirm from the mails before dropping the cell.
4. Two documents in one month do not fill the gap of another month.
5. Compare Drive with Falco in **both directions** by date and amount. Receipts photographed straight into Falco are often absent from Drive, and Belgian invoices sent only by email (removals, water, web shops) can be absent from Falco. Invoices that only exist in Falco through Peppol **are** a Drive gap, even if earlier trimesters never filed that vendor: download them from Falco (section 6) and file them in `depenses`.
6. Check the card statement line by line (the user may send screenshots): every charge needs an invoice in **both** Drive and Falco. It exposes subscriptions that never send mail, whose invoices sit only in the vendor's billing page. Card amounts are converted to euro, so match by date and vendor.
7. Sweep every Gmail PDF attachment of the trimester, all result pages, not only the known vendors: one-off purchases have no pattern to miss.

Compare by the month each document **covers** when the vendor bills ahead (health insurance) or behind (usage invoices). Separate:

- **Missing**: should exist by now. Search Gmail and the rest of Drive and give a link when found.
- **Not issued yet**: for example the last month's sales invoice, usage invoice or card statement.
- **Quarterly, once**: the VAT return and its accountant invoice, for the previous quarter.
- Invoices mentioned inside other documents (a reminder lists the invoices it is about).

**Company purchases only.** Shared accounts (marketplaces, shops, tickets) mix private and company orders, and a private one can still be billed to the company account. Check what was bought, the billed name and the PO note. If it looks private or names someone else, list it and ask before filing it; an order the user excludes is not a gap, so record it in private memory and stop reporting it.

macOS can block the terminal from `~/Downloads` ("Operation not permitted"). Do not work around it: ask the user to drag the files into the prompt (files given by full path are readable) or to copy them to a folder in their home directory. For split marketplace orders, the invoice amounts must add up to the order total. One marketplace download can bundle several invoices: read the invoice number on **every page**, split the PDF into one file per invoice before filing or uploading, and check the sum again. Falco shows a bundle as one invoice, or as "À découper".

Upload found files only when the user asks. With the connector's `create_file`, always set `disableConversionToGoogleType: true`, otherwise a PDF silently becomes a Google Doc; check that the result says `application/pdf`. Hosted invoice links in mails die after about 30 days, so fetch them monthly (HTTP 410 or "This URL has expired"): then the user must sign in to the vendor's portal. Never enter credentials. In cloud consoles, check every billing tab: prepaid and postpaid services have separate invoices. File zero-amount invoices in Drive only. A credit top-up whose usage is invoiced monthly is not an extra expense: file its payment receipt in Drive, and book only the usage invoices. Subaccounts usually share the main account's bill, so check the billing group before looking for separate invoices. When Peppol delivers the official invoice for a purchase, do not also upload its till receipt to the accounting app.

## 6. Falco: non-Belgian suppliers

Belgian suppliers reach Falco by themselves through Peppol. **Foreign ones (cloud, AI, app stores, marketplaces) do not**, so upload them when the user asks to update Falco. macOS desktop app, `scripts/falco.swift`:

```bash
swiftc -O scripts/falco.swift -o "$SCRATCH/falco"   # needs Accessibility permission
falco list            # all rows: date | type | number | supplier | file | amount | status
falco check FILE      # stage one file, verify, cancel: nothing uploaded
falco import FILE...  # upload, one at a time
falco download DIR NAME  # save one listed document; Peppol gives a zip
```

1. Restart Falco first (quit, `open -a Falco`), then open "Documents ajoutés". An empty or partial list (compare the row count with the last run) means Falco was not ready: run `falco list` again, or restart it once more. A session left open for days shows an old list and refuses every upload with "Une erreur est survenue lors de la mise en ligne du fichier".
2. `falco list`, then compare **supplier + date + amount** with the foreign invoices of the trimester, not the file name: the same invoice is often there under another name. Upload only what is absent.
3. Ask the user to keep hands off the keyboard: the file dialog needs two keystrokes and the script stops if Falco loses focus.
4. `falco import` the missing files, then `falco list` again. "En traitement" is normal for a minute; "Duplicata" means it was already there; "À confirmer" is the end state for this skill.
5. If an import fails, first close a file dialog left open (Escape). "no result" can mean the upload was silently lost: restart Falco, list again, and retry only if the file is absent. An import that hangs right after `falco list` is only slow: the list left every row loaded. Restart Falco and import before listing. "file dialog did not open" on the first try after a restart is common: run it once more.
6. Sales invoices belong in Falco too: check that all three months are there, not only the foreign purchases.
7. Files over 10-12 MB exceed the Drive and Gmail connector limits. If the supplier's mail links to a public invoice viewer, open it and fetch the PDF the page itself loads; compare its size with the Drive copy.

**Falco to Drive.** `falco download` one document at a time. A Peppol zip holds the XML, a preview PDF made by Falco and often the supplier's own PDF: file the supplier's PDF, use the preview only when there is none. Take vendor, number and issue date from the XML, and check that the amount equals the Falco list and that the company is billed. Falco ignores button presses while it is not frontmost, so the script activates it first; stop after three failures in a row.

**Many files into Drive.** In the signed-in Chrome, on the open folder: add an `<input type="file" multiple>` to the page, fill it with `file_upload` (under 10 MB per call), then dispatch `dragenter`, `dragover` and `drop` with a `DataTransfer` holding its files on the file list. Wait for the upload toast, remove the input, and re-list: the count must match and no name may appear twice.

Only upload and download. Never confirm, delete or book a document in Falco, and do not retry after an unclear result without reading the list.

## 7. Verify and report

Re-list the folders and check the counts: files before = files after + trashed. Report renames and duplicates briefly, then the missing table. Point out unpaid reminders with amount and due date; never pay anything.

## 8. Keep this skill current

Every trimester-docs run ends with an update of this skill: new user rules, new failure modes and their fix, corrected steps. General lessons go here; vendors, IDs and amounts go to the user's private memory. Commit and push following the repo's rules.
