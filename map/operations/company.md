<!-- Generated file — do not edit; regenerated with the SDK. -->

# Company — operations

Accessor: `client.company` · Source: `akta_pro/apis/company.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.company.company_enrichment

- **Route**: `GET /v1/company/enrichment`
- **Auth**: `x_api_key_auth`
- **Signature**: `def company_enrichment(company: str, *, sections: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query · `sections` — query
- **Returns (parsed)**: `V1CompanyEnrichmentResponse`
- **Returns (raw)**: `ApiResult[V1CompanyEnrichmentResponse, CompanyEnrichmentErrorBody]`
- **Error**: `CompanyEnrichmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyEnrichmentResponse` | `akta_pro/models/v1_company_enrichment_response.py` |
| `CompanyEnrichmentErrorBody` | `akta_pro/errors/company_enrichment_error.py` |

### client.company.company_search

- **Route**: `GET /v1/company/search`
- **Auth**: `x_api_key_auth`
- **Signature**: `def company_search(query: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query
- **Returns (parsed)**: `V1CompanySearchResponse`
- **Returns (raw)**: `ApiResult[V1CompanySearchResponse, CompanySearchErrorBody]`
- **Error**: `CompanySearchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanySearchResponse` | `akta_pro/models/v1_company_search_response.py` |
| `CompanySearchErrorBody` | `akta_pro/errors/company_search_error.py` |

### client.company.create_company_addition_request

- **Route**: `POST /v1/company/addition-requests`
- **Auth**: `x_api_key_auth`
- **Signature**: `def create_company_addition_request(body: CompanyAdditionRequest | CompanyAdditionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `V1CompanyAdditionRequestsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyAdditionRequestsResponse, CreateCompanyAdditionRequestErrorBody]`
- **Error**: `CreateCompanyAdditionRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `CompanyAdditionRequest` | `akta_pro/models/company_addition_request.py` |
| `CompanyAdditionRequestDict` | `akta_pro/models/company_addition_request.py` |
| `V1CompanyAdditionRequestsResponse` | `akta_pro/models/v1_company_addition_requests_response.py` |
| `CreateCompanyAdditionRequestErrorBody` | `akta_pro/errors/create_company_addition_request_error.py` |

### client.company.get_headcount_trends

- **Route**: `GET /v1/company/headcount-trends`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_headcount_trends(company: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query
- **Returns (parsed)**: `V1CompanyHeadcountTrendsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyHeadcountTrendsResponse, GetHeadcountTrendsErrorBody]`
- **Error**: `GetHeadcountTrendsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyHeadcountTrendsResponse` | `akta_pro/models/v1_company_headcount_trends_response.py` |
| `GetHeadcountTrendsErrorBody` | `akta_pro/errors/get_headcount_trends_error.py` |

### client.company.get_job_posts

- **Route**: `GET /v1/company/jobs`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_job_posts(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `V1CompanyJobsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyJobsResponse, GetJobPostsErrorBody]`
- **Error**: `GetJobPostsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyJobsResponse` | `akta_pro/models/v1_company_jobs_response.py` |
| `GetJobPostsErrorBody` | `akta_pro/errors/get_job_posts_error.py` |

### client.company.get_social_posts

- **Route**: `GET /v1/company/posts`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_social_posts(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query · `limit` — query · `offset` — query
- **Returns (parsed)**: `V1CompanyPostsResponse`
- **Returns (raw)**: `ApiResult[V1CompanyPostsResponse, GetSocialPostsErrorBody]`
- **Error**: `GetSocialPostsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyPostsResponse` | `akta_pro/models/v1_company_posts_response.py` |
| `GetSocialPostsErrorBody` | `akta_pro/errors/get_social_posts_error.py` |

### client.company.get_website_traffic

- **Route**: `GET /v1/company/website-traffic`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_website_traffic(company: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company`
- **Params**: `company` — query
- **Returns (parsed)**: `V1CompanyWebsiteTrafficResponse`
- **Returns (raw)**: `ApiResult[V1CompanyWebsiteTrafficResponse, GetWebsiteTrafficErrorBody]`
- **Error**: `GetWebsiteTrafficErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1CompanyWebsiteTrafficResponse` | `akta_pro/models/v1_company_website_traffic_response.py` |
| `GetWebsiteTrafficErrorBody` | `akta_pro/errors/get_website_traffic_error.py` |

### client.company.industry_search

- **Route**: `GET /v1/industry/search`
- **Auth**: `x_api_key_auth`
- **Signature**: `def industry_search(query: str, *, level: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query`
- **Params**: `query` — query · `level` — query
- **Returns (parsed)**: `V1IndustrySearchResponse`
- **Returns (raw)**: `ApiResult[V1IndustrySearchResponse, IndustrySearchErrorBody]`
- **Error**: `IndustrySearchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `V1IndustrySearchResponse` | `akta_pro/models/v1_industry_search_response.py` |
| `IndustrySearchErrorBody` | `akta_pro/errors/industry_search_error.py` |

