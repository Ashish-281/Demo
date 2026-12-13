# Developer guide · Build a file inventory

Use Python 3.10 or later to test a client without a token. The two sample responses represents successive pages from the [files endpoint](reference.md).

Save this example as `inventory.py` and run `python inventory.py`.

```python
pages = {
    None: {"files": [{"id": "f1", "name": "brief.pdf"}], "next": "p2"},
    "p2": {"files": [{"id": "f2", "name": "budget.csv"}], "next": None},
}

def inventory(fetch):
    cursor = None
    while True:
        page = fetch(cursor)
        for item in page["files"]:
            yield item["id"], item["name"]
        cursor = page["next"]
        if cursor is None:
            return

for file_id, name in inventory(pages.__getitem__):
    print(file_id, name)
```

Expected output

```text
f1 brief.pdf
f2 budget.csv
```

The callback keeps the transport seperate from the loop. To connect a client, supply a function that accepts a cursor and returns the decoded response. Follow the [request sequence](api-guide.md).

## Related topics

- [Test an empty folder](developer-guide/fixture.md)
- [Export inventory rows to CSV](developer-guide/csv.md)
