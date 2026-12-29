# Import a reading list

A reader moving from a spreadsheet can import a local CSV and safely retry after an interruption. This covers one library. Sharing and ongoing synchronization are out of scope.

## Behavior

The reader chooses a file with a stable book ID and a title per row. Show counts for new and unchanged books. Reject the whole file on a blank title or a conflicting title for an existing ID. Identify the offending row. Keep the existing library intact.

## Constraints and decisions

The library must work offline and survive restarts. The export is assumed to use UTF-8, which can be checked against a sample. Use a transaction in the existing SQLite store so validation and writes succeed or fail together.

## Acceptance examples

- Given book A, import matching A and new B. Show one unchanged and one added. Restart and repeat. Both IDs survive and the second run adds zero.
- Given A, import new C followed by a conflicting A. Identify row two of the data. After reopening the library, A retains its title and C is absent.

## Approach

First exercise rollback and replay against a disposable database. Then connect the file picker and check both examples through the running application.
