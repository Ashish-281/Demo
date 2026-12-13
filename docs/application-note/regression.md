# Run the export regression tests

Use a fixed input for each run. Exclude the header when counting rows.

| Input pages | Requests | Rows | Failure detected |
| --- | --- | --- | --- |
| One empty page | 1 | 0 | Phantom row |
| One page with f1 | 1 | 1 | First and final page skipped |
| Two pages with f1 then f2 | 2 | 2 | Last page skipped |

Compare IDs as well as counts. Two copies of `f1` would pass the row count while still losing `f2`. See the [empty-folder test](../developer-guide/fixture.md) for an executable example.
