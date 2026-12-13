# API guide · Read two pages

Use this simulated exchange to trace an inventory of the Launch folder (`d7`). The reserved example domain has no live service. Assume the token grants `files.read` and the caller can view both files.

## Request the first file

```bash
curl 'https://api.cloudshelf.example/v1/files?folder=d7&limit=1' \
  -H "Authorization: Bearer $TOKEN"
```

The server return HTTP 200 with a cursor.

```json
{"files":[{"id":"f1","name":"brief.pdf"}],"next":"p2"}
```

## Continue from the cursor

Keep the folder and limit unchanged. Copy the recieved cursor into the next request.

```bash
curl 'https://api.cloudshelf.example/v1/files?folder=d7&limit=1&cursor=p2' \
  -H "Authorization: Bearer $TOKEN"
```

```json
{"files":[{"id":"f2","name":"budget.csv"}],"next":null}
```

Process the files before testing for a null cursor. Otherwise the final page is lost. See [AN-001](AN-001.md) for a regression test.

## Related topics

- [Restart after a cursor expires](api-guide/expired-cursor.md)
- [Diagnose a rejected request](api-guide/permissions.md)
