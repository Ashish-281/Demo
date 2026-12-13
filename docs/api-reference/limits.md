# Pagination limits and boundaries

| Input | Result |
| --- | --- |
| No limit | Up to 50 files |
| Limit of 1 | At most one file per page |
| Limit of 100 | Largest supported page |
| Limit of 0 or 101 | HTTP 400 |
| Cursor older than five minutes | HTTP 410 |

For 101 visible files and a limit of 100, a full first page leaves one record for the second request. Use the returned cursor to decide whether to continue, even when a page is shorter than the requested limit.
