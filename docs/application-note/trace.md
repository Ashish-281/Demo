# Compare request and export counts

For a two-file folder, set the page size to one. Capture counts immediately after decoding each response and again after writing its rows.

| Request | Returned ID | Next cursor | Expected cumulative rows | Faulty export |
| --- | --- | --- | --- | --- |
| 1 | f1 | p2 | 1 | 1 |
| 2 | f2 | null | 2 | 1 |

The counts diverge on the second request. Since the response includes `f2`, inspect the code between decoding the response and writing the CSV row.
