<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListGeneration — operations

Accessor: `client.list_generation` · Source: `akta_pro/apis/list_generation.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_generation.generate_company_list

- **Route**: `POST /v1/list/generate/companies/`
- **Auth**: `x_api_key_auth`
- **Signature**: `def generate_company_list(body: ListGenerationRequest | ListGenerationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListGenerationResponse`
- **Returns (raw)**: `ApiResult[ListGenerationResponse, GenerateCompanyListErrorBody]`
- **Error**: `GenerateCompanyListErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGenerationRequest` | `akta_pro/models/list_generation_request.py` |
| `ListGenerationRequestDict` | `akta_pro/models/list_generation_request.py` |
| `ListGenerationResponse` | `akta_pro/models/list_generation_response.py` |
| `GenerateCompanyListErrorBody` | `akta_pro/errors/generate_company_list_error.py` |
| `Error` | `akta_pro/models/error.py` |

### client.list_generation.translate_query

- **Route**: `POST /v1/list/filter-builder/`
- **Auth**: `x_api_key_auth`
- **Signature**: `def translate_query(body: TranslateQueryRequest | TranslateQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TranslateQueryResponse`
- **Returns (raw)**: `ApiResult[TranslateQueryResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `TranslateQueryRequest` | `akta_pro/models/translate_query_request.py` |
| `TranslateQueryRequestDict` | `akta_pro/models/translate_query_request.py` |
| `TranslateQueryResponse` | `akta_pro/models/translate_query_response.py` |

