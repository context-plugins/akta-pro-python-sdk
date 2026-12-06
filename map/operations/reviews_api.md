<!-- Generated file — do not edit; regenerated with the SDK. -->

# ReviewsApi — operations

Accessor: `client.reviews_api` · Source: `akta_pro/apis/reviews_api.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.reviews_api.get_employee_reviews

- **Route**: `GET /v1/company/employee-reviews`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_employee_reviews(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `V1CompanyEmployeeReviewsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyEmployeeReviewsResponse, GetEmployeeReviewsErrorBody]`
- **Error**: `GetEmployeeReviewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyEmployeeReviewsResponse` | `akta_pro/models/v1_company_employee_reviews_response.py` |
| `GetEmployeeReviewsErrorBody` | `akta_pro/errors/get_employee_reviews_error.py` |

### client.reviews_api.get_product_reviews

- **Route**: `GET /v1/company/product-reviews`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_product_reviews(company: str, *, products: list[str] | None = None, limit: int | None = 0, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query · `products` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `V1CompanyProductReviewsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyProductReviewsResponse, GetProductReviewsErrorBody]`
- **Error**: `GetProductReviewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyProductReviewsResponse` | `akta_pro/models/v1_company_product_reviews_response.py` |
| `GetProductReviewsErrorBody` | `akta_pro/errors/get_product_reviews_error.py` |

