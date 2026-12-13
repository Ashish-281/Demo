# Diagnose a rejected request

Check the HTTP status before changing the query parameters.

- For **401**, confirm that the request includes the bearer header. Replace an expired token and repeat the same request.
- For **403**, check the token scope and confirm that the signed-in account can open the folder. A fresh token with the same missing permission will fail again.

Record the status and folder ID for support. Omit the bearer token from screenshots and logs.
