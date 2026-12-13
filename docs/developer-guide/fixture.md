# Test an empty folder

Save the [inventory example](../developer.md) as `inventory.py`. Add the following test at the end of the file and run `python inventory.py`.

```python
calls = []

def empty_folder(cursor):
    calls.append(cursor)
    return {"files": [], "next": None}

assert list(inventory(empty_folder)) == []
assert calls == [None]
```

The original two rows still print. A passing test adds no output. The second assertion catches a client that requests another page after receiving a null cursor.
