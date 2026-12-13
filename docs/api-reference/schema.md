# File and page fields

| Field | JSON type | Meaning |
| --- | --- | --- |
| `files` | array | Visible files on this page, possibly empty |
| `files[].id` | string | File identifier used to compare rows |
| `files[].name` | string | Display name, including any extension |
| `next` | string or null | Cursor for the next request or end of results |

A final page can contain records.

```json
{"files":[{"id":"f2","name":"budget.csv"}],"next":null}
```

The JSON value `null` differs from the string `"null"`. Only the former ends the sample traversal.
