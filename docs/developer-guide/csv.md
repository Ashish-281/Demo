# Export inventory rows to CSV

Append this block to `inventory.py` and run the script in a directory without an existing `inventory.csv`. Exclusive creation protects an earlier export.

```python
import csv

with open("inventory.csv", "x", newline="", encoding="utf-8") as stream:
    writer = csv.writer(stream)
    writer.writerow(["id", "name"])
    writer.writerows(inventory(pages.__getitem__))
```

Open the CSV and check for one header and two data rows. Use the ID when comparing exports because two files may share a name.
