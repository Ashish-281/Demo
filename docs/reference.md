# API reference · List files

`GET https://api.cloudshelf.example/v1/files` lists visible files directly inside one folder in ascending ID order. Subfolders are excluded. Supply a bearer token with the `files.read` scope.

## Query parameters

| Name | Type | Rules |
| --- | --- | --- |
| `folder` | string | Required folder ID |
| `limit` | integer | Optional, 1–100 inclusive, default 50 |
| `cursor` | string | Omit on the first request. Reuse the previous non-null token with the same folder and limit. |

Each cursor expire five minutes after issue.

## Response

HTTP 200 returns a JSON object. The `files` array contains objects with string fields `id` and `name`. The `next` field contains an opaque string or null. An empty folder returns `{"files":[],"next":null}`.

## Errors

| Status | Cause | Recovery |
| --- | --- | --- |
| 400 | Invalid limit or mismatched cursor | Correct the paramater and restart |
| 401 | Missing or expired token | Obtain a fresh token |
| 403 | Insufficient scope or folder access | Check both grants |
| 410 | Expired cursor | Discard the partial inventory and restart |

See the [API guide](api-guide.md) for example requests.

## Related topics

- [File and page fields](api-reference/schema.md)
- [Pagination limits and boundaries](api-reference/limits.md)
