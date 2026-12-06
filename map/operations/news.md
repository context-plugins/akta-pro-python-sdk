<!-- Generated file — do not edit; regenerated with the SDK. -->

# News — operations

Accessor: `client.news` · Source: `akta_pro/apis/news.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.news.get_news

- **Route**: `GET /v1/news`
- **Auth**: `x_api_key_auth`
- **Signature**: `def get_news(*, company: str | None = None, primary_company: str | None = None, industry: str | None = None, query: str | None = None, title: str | None = None, start_date: Date | None = None, end_date: Date | None = None, limit: int | None = 10, offset: int | None = 0, group_articles: bool | None = None, news_score_list: NewsScoreListOrStr | None = None, countries: str | None = None, blacklisted: str | None = None, type_list: str | None = None, sentiment_list: str | None = None, entity_person_list: str | None = None, entity_location_list: str | None = None, entity_product_list: str | None = None, entity_event_list: str | None = None, naics_code_list: str | None = None, sic_code_list: str | None = None, iptc_code_list: str | None = None, iab_code_list: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `company` — query · `primary_company` — query · `industry` — query · `query` — query · `title` — query · `start_date` — query · `end_date` — query · `limit` — query · `offset` — query · `group_articles` — query · `news_score_list` — query · `countries` — query · `blacklisted` — query · `type_list` — query · `sentiment_list` — query · `entity_person_list` — query · `entity_location_list` — query · `entity_product_list` — query · `entity_event_list` — query · `naics_code_list` — query · `sic_code_list` — query · `iptc_code_list` — query · `iab_code_list` — query
- **Returns (parsed)**: `V1NewsResponse`
- **Returns (raw)**: `ApiResult[V1NewsResponse, GetNewsErrorBody]`
- **Error**: `GetNewsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `NewsScoreListOrStr` | `akta_pro/models/enums/news_score_list.py` |
| `V1NewsResponse` | `akta_pro/models/v1_news_response.py` |
| `GetNewsErrorBody` | `akta_pro/errors/get_news_error.py` |

