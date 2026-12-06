<!-- Generated file — do not edit; regenerated with the SDK. -->

# SupportingApIs — operations

Accessor: `client.supporting_ap_is` · Source: `akta_pro/apis/supporting_ap_is.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.supporting_ap_is.get_request_status

- **Route**: `GET /v1/status/{request_id}`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_request_status(request_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `request_id`
- **Params**: `request_id` — path
- **Returns (parsed)**: `V1StatusResponse`
- **Returns (raw)**: `ApiResult[V1StatusResponse, GetRequestStatusErrorBody]`
- **Error**: `GetRequestStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1StatusResponse` | `akta_pro/models/v1_status_response.py` |
| `GetRequestStatusErrorBody` | `akta_pro/errors/get_request_status_error.py` |

