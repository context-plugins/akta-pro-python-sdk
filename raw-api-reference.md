# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AktaProClient](akta_pro/client.py)

## Company

> Source: [Company](akta_pro/apis/company.py)

<details>
<summary><code>def company_enrichment(company: str, *, sections: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyEnrichmentResponse, CompanyEnrichmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve structured company data — firmographics, funding, headcount, web traffic, business model, and financials.
Specify which sections you need; only requested sections are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.company_enrichment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanyEnrichmentErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.company_enrichment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyEnrichmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanyEnrichmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'https://canva.com') or a company UUID (e.g. '00031n-tesla'). The UUID can be obtained from the Company Search API. |
| <code>sections</code> | <code>str \| None</code> | Comma-separated list of sections to return. Copy-paste example: `firmographic,business_model,company_assessment,trust_signal,company_hierarchy,digital_presence,financial_estimate,location,management_profile,product_offering,strategic_signal,customer_profile,industry,technology,funding_detail,mna_and_investment`. Note: `funding_detail` and `mna_and_investment` are available on the subscription and Enterprise tier only.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyEnrichmentResponse](akta_pro/models/v1_company_enrichment_response.py), [CompanyEnrichmentErrorBody](akta_pro/errors/company_enrichment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyEnrichmentResponse](akta_pro/models/v1_company_enrichment_response.py)</code> -- Enrichment data returned

**On `Failure`**: `error` is <code>[CompanyEnrichmentErrorBody](akta_pro/errors/company_enrichment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def company_search(query: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanySearchResponse, CompanySearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resolve a company name, website domain, or UUID into a structured company record.
This is a free endpoint — it does not consume API credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.company_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanySearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanySearchErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.company_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanySearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompanySearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | A company name, website. The backend automatically resolves the input type. Examples: https://canva.com, canva |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanySearchResponse](akta_pro/models/v1_company_search_response.py), [CompanySearchErrorBody](akta_pro/errors/company_search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanySearchResponse](akta_pro/models/v1_company_search_response.py)</code> -- Search results returned

**On `Failure`**: `error` is <code>[CompanySearchErrorBody](akta_pro/errors/company_search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_company_addition_request(body: CompanyAdditionRequest | CompanyAdditionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyAdditionRequestsResponse, CreateCompanyAdditionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a company that is not yet in akta.pro's database to be added, returning a request ID to track, or the existing company if it is already present.
This is a free endpoint — it does not consume API credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.create_company_addition_request(
    CompanyAdditionRequest(company_name="some example string", website="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyAdditionRequestsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCompanyAdditionRequestErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.create_company_addition_request(
    CompanyAdditionRequest(company_name="some example string", website="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyAdditionRequestsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCompanyAdditionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CompanyAdditionRequest](akta_pro/models/company_addition_request.py) \| [CompanyAdditionRequestDict](akta_pro/models/company_addition_request.py)</code> | Company addition request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyAdditionRequestsResponse](akta_pro/models/v1_company_addition_requests_response.py), [CreateCompanyAdditionRequestErrorBody](akta_pro/errors/create_company_addition_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyAdditionRequestsResponse](akta_pro/models/v1_company_addition_requests_response.py)</code> -- Company addition response

**On `Failure`**: `error` is <code>[CreateCompanyAdditionRequestErrorBody](akta_pro/errors/create_company_addition_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_headcount_trends(company: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyHeadcountTrendsResponse, GetHeadcountTrendsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a company's LinkedIn-sourced headcount data, including total employee count, historical growth trends, and a functional breakdown of the workforce.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.get_headcount_trends("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyHeadcountTrendsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHeadcountTrendsErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.get_headcount_trends("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyHeadcountTrendsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetHeadcountTrendsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyHeadcountTrendsResponse](akta_pro/models/v1_company_headcount_trends_response.py), [GetHeadcountTrendsErrorBody](akta_pro/errors/get_headcount_trends_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyHeadcountTrendsResponse](akta_pro/models/v1_company_headcount_trends_response.py)</code> -- Headcount trends data returned

**On `Failure`**: `error` is <code>[GetHeadcountTrendsErrorBody](akta_pro/errors/get_headcount_trends_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_posts(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyJobsResponse, GetJobPostsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches live LinkedIn and Indeed job listings for a company, including title, location, description, compensation, experience level, and extracted key skills.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.get_job_posts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobPostsErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.get_job_posts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyJobsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobPostsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of job listings to return.<br>**Default**: <code>10</code> |
| <code>offset</code> | <code>int \| None</code> | Number of listings to skip before returning records.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyJobsResponse](akta_pro/models/v1_company_jobs_response.py), [GetJobPostsErrorBody](akta_pro/errors/get_job_posts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyJobsResponse](akta_pro/models/v1_company_jobs_response.py)</code> -- Job posts returned

**On `Failure`**: `error` is <code>[GetJobPostsErrorBody](akta_pro/errors/get_job_posts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_social_posts(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyPostsResponse, GetSocialPostsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches social media posts published by a company, including content type, text, publish date, paid/repost flags, an AI classification, and detailed engagement metrics.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.get_social_posts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyPostsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSocialPostsErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.get_social_posts("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyPostsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSocialPostsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of posts to return.<br>**Default**: <code>10</code> |
| <code>offset</code> | <code>int \| None</code> | Number of posts to skip before returning records.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyPostsResponse](akta_pro/models/v1_company_posts_response.py), [GetSocialPostsErrorBody](akta_pro/errors/get_social_posts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyPostsResponse](akta_pro/models/v1_company_posts_response.py)</code> -- Social posts returned

**On `Failure`**: `error` is <code>[GetSocialPostsErrorBody](akta_pro/errors/get_social_posts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_website_traffic(company: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyWebsiteTrafficResponse, GetWebsiteTrafficErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a company's website traffic signals, including engagement metrics, historical monthly visit estimates, and a breakdown of traffic by acquisition source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.get_website_traffic("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyWebsiteTrafficResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebsiteTrafficErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.get_website_traffic("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyWebsiteTrafficResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWebsiteTrafficErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyWebsiteTrafficResponse](akta_pro/models/v1_company_website_traffic_response.py), [GetWebsiteTrafficErrorBody](akta_pro/errors/get_website_traffic_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyWebsiteTrafficResponse](akta_pro/models/v1_company_website_traffic_response.py)</code> -- Website traffic data returned

**On `Failure`**: `error` is <code>[GetWebsiteTrafficErrorBody](akta_pro/errors/get_website_traffic_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def industry_search(query: str, *, level: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1IndustrySearchResponse, IndustrySearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resolves an industry from a free-text query and returns matching industry codes ranked by similarity.
This is a free endpoint — it does not consume API credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.company.with_raw_response.industry_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1IndustrySearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndustrySearchErrorBody
```

**Async**

```python
result = await async_client.company.with_raw_response.industry_search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1IndustrySearchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IndustrySearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query</code> | <code>str</code> | Free-text industry name or topic to search for. Example: 'warehouse automation' |
| <code>level</code> | <code>str \| None</code> | Restrict results to one or more levels of the industry taxonomy hierarchy. Accepts a single level or a comma-separated list of multiple levels. Available values: l1, l2, l3, l4, all. Default is l4.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1IndustrySearchResponse](akta_pro/models/v1_industry_search_response.py), [IndustrySearchErrorBody](akta_pro/errors/industry_search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1IndustrySearchResponse](akta_pro/models/v1_industry_search_response.py)</code> -- Industry search results returned

**On `Failure`**: `error` is <code>[IndustrySearchErrorBody](akta_pro/errors/industry_search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListGeneration

> Source: [ListGeneration](akta_pro/apis/list_generation.py)

<details>
<summary><code>def generate_company_list(body: ListGenerationRequest | ListGenerationRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGenerationResponse, GenerateCompanyListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Build targeted company lists using structured filters or natural language queries, with optional data enrichment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_generation.with_raw_response.generate_company_list(ListGenerationRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGenerationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateCompanyListErrorBody
```

**Async**

```python
result = await async_client.list_generation.with_raw_response.generate_company_list(ListGenerationRequest())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGenerationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GenerateCompanyListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListGenerationRequest](akta_pro/models/list_generation_request.py) \| [ListGenerationRequestDict](akta_pro/models/list_generation_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[ListGenerationResponse](akta_pro/models/list_generation_response.py), [GenerateCompanyListErrorBody](akta_pro/errors/generate_company_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGenerationResponse](akta_pro/models/list_generation_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[GenerateCompanyListErrorBody](akta_pro/errors/generate_company_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Error](akta_pro/models/error.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def translate_query(body: TranslateQueryRequest | TranslateQueryRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TranslateQueryResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Converts natural language queries into structured filter conditions for the List Generation API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_generation.with_raw_response.translate_query(TranslateQueryRequest(query="some example string"))
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TranslateQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_generation.with_raw_response.translate_query(
    TranslateQueryRequest(query="some example string")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TranslateQueryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TranslateQueryRequest](akta_pro/models/translate_query_request.py) \| [TranslateQueryRequestDict](akta_pro/models/translate_query_request.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[TranslateQueryResponse](akta_pro/models/translate_query_response.py), [RawError](akta_pro/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[TranslateQueryResponse](akta_pro/models/translate_query_response.py)</code> -- Successful response

**On `Failure`**: `error` is <code>[RawError](akta_pro/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## News

> Source: [News](akta_pro/apis/news.py)

<details>
<summary><code>def get_news(*, company: str | None = None, primary_company: str | None = None, industry: str | None = None, query: str | None = None, title: str | None = None, start_date: Date | None = None, end_date: Date | None = None, limit: int | None = 10, offset: int | None = 0, group_articles: bool | None = None, news_score_list: NewsScoreListOrStr | None = None, countries: str | None = None, blacklisted: str | None = None, type_list: str | None = None, sentiment_list: str | None = None, entity_person_list: str | None = None, entity_location_list: str | None = None, entity_product_list: str | None = None, entity_event_list: str | None = None, naics_code_list: str | None = None, sic_code_list: str | None = None, iptc_code_list: str | None = None, iab_code_list: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1NewsResponse, GetNewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetch enriched news articles for a company or industry. Each article includes AI-generated summary, full text, sentiment, event tags, industry classifications, and resolved company mentions.
Results are returned synchronously — no polling required.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.news.with_raw_response.get_news()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1NewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsErrorBody
```

**Async**

```python
result = await async_client.news.with_raw_response.get_news()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1NewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str \| None</code> | Website (e.g. 'https://canva.com') or company UUID returned by the Company Search API.<br>**Default**: <code>None</code> |
| <code>primary_company</code> | <code>str \| None</code> | Filter to return only articles where the specified company is the primary company featured. Cannot be used with the `company` parameter.<br>**Default**: <code>None</code> |
| <code>industry</code> | <code>str \| None</code> | Comma separated list of industry codes to filter articles by. Use industry search endpoint to fetch the list of industry codes for a given industry topic.<br>**Default**: <code>None</code> |
| <code>query</code> | <code>str \| None</code> | Topic name to search articles. Allows open-ended topic name. Eg. Crude oil price developments<br>**Default**: <code>None</code> |
| <code>title</code> | <code>str \| None</code> | Searches articles based on the title entered.<br>**Default**: <code>None</code> |
| <code>start_date</code> | <code>Date \| None</code> | Start of the date range, formatted as YYYY-MM-DD. Non-enterprise plans are limited to a 6-month lookback.<br>**Default**: <code>None</code> |
| <code>end_date</code> | <code>Date \| None</code> | End of the date range, formatted as YYYY-MM-DD. Default = today.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of news articles to return. Default = 10, Max = 100.<br>**Default**: <code>10</code> |
| <code>offset</code> | <code>int \| None</code> | Number of results to skip before returning records. Use with limit for pagination.<br>**Default**: <code>0</code> |
| <code>group_articles</code> | <code>bool \| None</code> | Accepts boolean. True will group similar articles from the same event.<br>**Default**: <code>None</code> |
| <code>news_score_list</code> | <code>[NewsScoreListOrStr](akta_pro/models/enums/news_score_list.py) \| None</code> | Filter by news score tier. Accepted values: High, Medium, Low, all. Default = all<br>**Default**: <code>None</code> |
| <code>countries</code> | <code>str \| None</code> | Filters articles based on the country of the event. Comma separated list of ISO country codes.<br>**Default**: <code>None</code> |
| <code>blacklisted</code> | <code>str \| None</code> | Comma separated list of publisher domains to exclude.<br>**Default**: <code>None</code> |
| <code>type_list</code> | <code>str \| None</code> | Filter by news type. Download full list from https://playground.akta.pro/news-tags.csv. Default = all.<br>**Default**: <code>None</code> |
| <code>sentiment_list</code> | <code>str \| None</code> | Comma-separated list of sentiments to filter by. Accepted values: positive, negative, neutral, all. Default = all. Example: sentiment_list=positive,negative<br>**Default**: <code>None</code> |
| <code>entity_person_list</code> | <code>str \| None</code> | Comma separated list of people names.<br>**Default**: <code>None</code> |
| <code>entity_location_list</code> | <code>str \| None</code> | Comma separated list of locations.<br>**Default**: <code>None</code> |
| <code>entity_product_list</code> | <code>str \| None</code> | Comma separated list of product names.<br>**Default**: <code>None</code> |
| <code>entity_event_list</code> | <code>str \| None</code> | Comma separated list of event names.<br>**Default**: <code>None</code> |
| <code>naics_code_list</code> | <code>str \| None</code> | Comma separated list of NAICS codes.<br>**Default**: <code>None</code> |
| <code>sic_code_list</code> | <code>str \| None</code> | Comma separated list of SIC codes.<br>**Default**: <code>None</code> |
| <code>iptc_code_list</code> | <code>str \| None</code> | Comma separated list of IPTC codes.<br>**Default**: <code>None</code> |
| <code>iab_code_list</code> | <code>str \| None</code> | Comma separated list of IAB codes.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1NewsResponse](akta_pro/models/v1_news_response.py), [GetNewsErrorBody](akta_pro/errors/get_news_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1NewsResponse](akta_pro/models/v1_news_response.py)</code> -- News articles returned

**On `Failure`**: `error` is <code>[GetNewsErrorBody](akta_pro/errors/get_news_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ReviewsApi

> Source: [ReviewsApi](akta_pro/apis/reviews_api.py)

<details>
<summary><code>def get_employee_reviews(company: str, *, limit: int | None = 10, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyEmployeeReviewsResponse, GetEmployeeReviewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetch a company's employee review data including overall ratings, dimension-level ratings (culture, work-life balance, senior management and more) and individual employee reviews.
Results are returned in the API response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reviews_api.with_raw_response.get_employee_reviews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyEmployeeReviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEmployeeReviewsErrorBody
```

**Async**

```python
result = await async_client.reviews_api.with_raw_response.get_employee_reviews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyEmployeeReviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEmployeeReviewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>limit</code> | <code>int \| None</code> | Maximum number of reviews to return.<br>**Default**: <code>10</code> |
| <code>offset</code> | <code>int \| None</code> | Number of reviews to skip before returning records. Use with limit for pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyEmployeeReviewsResponse](akta_pro/models/v1_company_employee_reviews_response.py), [GetEmployeeReviewsErrorBody](akta_pro/errors/get_employee_reviews_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyEmployeeReviewsResponse](akta_pro/models/v1_company_employee_reviews_response.py)</code> -- Employee reviews returned

**On `Failure`**: `error` is <code>[GetEmployeeReviewsErrorBody](akta_pro/errors/get_employee_reviews_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_product_reviews(company: str, *, products: list[str] | None = None, limit: int | None = 0, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1CompanyProductReviewsResponse, GetProductReviewsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches a company's product catalog and detailed reviews per product including ratings, star distribution, pros, cons, pricing and individual review content.
Results are returned in the API response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.reviews_api.with_raw_response.get_product_reviews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyProductReviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductReviewsErrorBody
```

**Async**

```python
result = await async_client.reviews_api.with_raw_response.get_product_reviews("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1CompanyProductReviewsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProductReviewsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>company</code> | <code>str</code> | Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company Search API. |
| <code>products</code> | <code>list&#91;str&#93; \| None</code> | List of product_id values to fetch reviews for. Pass the parameter multiple times to request more than one product. If omitted, the response returns the product list only.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | Maximum number of reviews to return per product. Only applies when products is provided.<br>**Default**: <code>0</code> |
| <code>offset</code> | <code>int \| None</code> | Number of reviews to skip before returning records. Use with limit for pagination.<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1CompanyProductReviewsResponse](akta_pro/models/v1_company_product_reviews_response.py), [GetProductReviewsErrorBody](akta_pro/errors/get_product_reviews_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1CompanyProductReviewsResponse](akta_pro/models/v1_company_product_reviews_response.py)</code> -- Product reviews returned

**On `Failure`**: `error` is <code>[GetProductReviewsErrorBody](akta_pro/errors/get_product_reviews_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SupportingApIs

> Source: [SupportingApIs](akta_pro/apis/supporting_ap_is.py)

<details>
<summary><code>def get_request_status(request_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[V1StatusResponse, GetRequestStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current status of an asynchronous request, such as a company addition request, by its request ID.
This is a free endpoint — it does not consume API credits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.supporting_ap_is.with_raw_response.get_request_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1StatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestStatusErrorBody
```

**Async**

```python
result = await async_client.supporting_ap_is.with_raw_response.get_request_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type V1StatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRequestStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_id</code> | <code>str</code> | The unique identifier of the request to check, returned when the original request was submitted. Example: 2db01b38-5c81-4b3f-b76d-8b36aeed603b |
| <code>request_options</code> | <code>[RequestOptionsOrDict](akta_pro/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](akta_pro/core/results.py)&#91;[V1StatusResponse](akta_pro/models/v1_status_response.py), [GetRequestStatusErrorBody](akta_pro/errors/get_request_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[V1StatusResponse](akta_pro/models/v1_status_response.py)</code> -- Status response

**On `Failure`**: `error` is <code>[GetRequestStatusErrorBody](akta_pro/errors/get_request_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401 | <code>[RawError](akta_pro/core/results.py)</code> |
| anything unmapped | <code>[RawError](akta_pro/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

