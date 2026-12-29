# Import books into an existing reading list

A reader can import a spreadsheet into one offline library and safely retry after an interruption. Editing existing books, sharing and ongoing synchronization are out of scope.

## Contract

The reader selects a CSV with header `id,title`. Show counts of new and unchanged books. Compare titles exactly by stable ID. Count matching repeats as unchanged, including repeats within the file. Insert new books as unread. Preserve existing titles, reading status and the manual add flow.

Reject the whole file for a wrong header, blank field or conflicting title for the same ID. Identify the header or first invalid data record, counting from one after the header. A restart must reveal either the entire import or none of it.

## Acceptance and checks

| Starting state and action | Expected result | Verification |
| --- | --- | --- |
| A is read. Import matching A and two copies of new B. | One added, two unchanged. A stays read and B is unread. | Import through the file picker and inspect both records after reopening. |
| Repeat the same import after restart. | Zero added, three unchanged. | Check displayed counts and query the store for duplicate IDs. |
| Import new C followed by a conflicting title for A. | Error at record 2. No C. A unchanged. | Run against a disposable library and inspect persisted rows. Repeat with a blank title and with two conflicting rows for C. |
| Choose a file without a header. Then add D manually. | Header error, no import. D appears once. | Exercise both actions through the existing UI. |

## Approach

Assume UTF-8 pending a sample export. Reuse the existing SQLite store. Test rollback by interrupting a transaction before commit, then exercise replay. Connect the picker and check the full journey including manual entry.
