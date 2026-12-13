# Restart after a cursor expires

Suppose the first request returned `f1` and you paused for six minutes. The cursor has expired. Reusing it returns HTTP 410.

1. Discard the partial list for this run.
2. Repeat the request for folder `d7` with the same limit and omit the cursor.
3. Append each page to a fresh list. Stop after processing the page with a null cursor.

For the unchanged sample folder, the finished list contains `f1` and `f2` exactly once. Appending the restarted results to the original list would duplicate `f1`.
