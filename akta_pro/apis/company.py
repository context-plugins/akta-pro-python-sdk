from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.company_enrichment_error import CompanyEnrichmentErrorBody, company_enrichment_error_mapper
from ..errors.company_search_error import CompanySearchErrorBody, company_search_error_mapper
from ..errors.create_company_addition_request_error import (
    CreateCompanyAdditionRequestErrorBody,
    create_company_addition_request_error_mapper,
)
from ..errors.get_headcount_trends_error import GetHeadcountTrendsErrorBody, get_headcount_trends_error_mapper
from ..errors.get_job_posts_error import GetJobPostsErrorBody, get_job_posts_error_mapper
from ..errors.get_social_posts_error import GetSocialPostsErrorBody, get_social_posts_error_mapper
from ..errors.get_website_traffic_error import GetWebsiteTrafficErrorBody, get_website_traffic_error_mapper
from ..errors.industry_search_error import IndustrySearchErrorBody, industry_search_error_mapper
from ..models.company_addition_request import CompanyAdditionRequest, CompanyAdditionRequestDict
from ..models.v1_company_addition_requests_response import V1CompanyAdditionRequestsResponse
from ..models.v1_company_enrichment_response import V1CompanyEnrichmentResponse
from ..models.v1_company_headcount_trends_response import V1CompanyHeadcountTrendsResponse
from ..models.v1_company_jobs_response import V1CompanyJobsResponse
from ..models.v1_company_posts_response import V1CompanyPostsResponse
from ..models.v1_company_search_response import V1CompanySearchResponse
from ..models.v1_company_website_traffic_response import V1CompanyWebsiteTrafficResponse
from ..models.v1_industry_search_response import V1IndustrySearchResponse
from ..server.server import Server


class Company:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CompanyWithRawResponse(client, server, auth)

    def company_enrichment(
        self, company: str, *, sections: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> V1CompanyEnrichmentResponse:
        """Retrieve structured company data — firmographics, funding, headcount, web traffic, business model, and
        financials. Specify which sections you need; only requested sections are returned.

        Args:
            company: Company website (e.g. 'https://canva.com') or a company UUID (e.g. '00031n-tesla'). The UUID can be
                obtained from the Company Search API.
            sections: Comma-separated list of sections to return. Copy-paste example:
                ``firmographic,business_model,company_assessment,trust_signal,company_hierarchy,digital_presence,financial_estimate,location,management_profile,product_offering,strategic_signal,customer_profile,industry,technology,funding_detail,mna_and_investment``.
                Note: ``funding_detail`` and ``mna_and_investment`` are available on the subscription and Enterprise
                tier only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enrichment data returned

        Raises:
            ApiError: Bad request — invalid company identifier. Unauthorized — missing or invalid API key. Forbidden —
                insufficient access for requested section. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.company_enrichment(company, sections=sections, request_options=request_options)
        )

    def company_search(
        self, query: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1CompanySearchResponse:
        """Resolve a company name, website domain, or UUID into a structured company record. This is a free endpoint —
        it does not consume API credits.

        Args:
            query: A company name, website. The backend automatically resolves the input type. Examples:
                https://canva.com, canva
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results returned

        Raises:
            ApiError: Bad request — missing or malformed query parameter. Unauthorized — missing or invalid API key.
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.company_search(query, request_options=request_options))

    def create_company_addition_request(
        self,
        body: CompanyAdditionRequest | CompanyAdditionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1CompanyAdditionRequestsResponse:
        """Submits a company that is not yet in akta.pro's database to be added, returning a request ID to track, or the
        existing company if it is already present. This is a free endpoint — it does not consume API credits.

        Args:
            body: Company addition request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Company addition response

        Raises:
            ApiError: Bad request — invalid parameters. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_company_addition_request(body, request_options=request_options))

    def get_headcount_trends(
        self, company: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1CompanyHeadcountTrendsResponse:
        """Fetches a company's LinkedIn-sourced headcount data, including total employee count, historical growth
        trends, and a functional breakdown of the workforce.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Headcount trends data returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_headcount_trends(company, request_options=request_options))

    def get_job_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1CompanyJobsResponse:
        """Fetches live LinkedIn and Indeed job listings for a company, including title, location, description,
        compensation, experience level, and extracted key skills.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of job listings to return.
            offset: Number of listings to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Job posts returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_job_posts(company, limit=limit, offset=offset, request_options=request_options)
        )

    def get_social_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1CompanyPostsResponse:
        """Fetches social media posts published by a company, including content type, text, publish date, paid/repost
        flags, an AI classification, and detailed engagement metrics.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of posts to return.
            offset: Number of posts to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Social posts returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_social_posts(
                company, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_website_traffic(
        self, company: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1CompanyWebsiteTrafficResponse:
        """Fetches a company's website traffic signals, including engagement metrics, historical monthly visit
        estimates, and a breakdown of traffic by acquisition source.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website traffic data returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_website_traffic(company, request_options=request_options))

    def industry_search(
        self, query: str, *, level: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> V1IndustrySearchResponse:
        """Resolves an industry from a free-text query and returns matching industry codes ranked by similarity. This is
        a free endpoint — it does not consume API credits.

        Args:
            query: Free-text industry name or topic to search for. Example: 'warehouse automation'
            level: Restrict results to one or more levels of the industry taxonomy hierarchy. Accepts a single level or
                a comma-separated list of multiple levels. Available values: l1, l2, l3, l4, all. Default is l4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Industry search results returned

        Raises:
            ApiError: Bad request — missing or malformed query parameter. Unauthorized — missing or invalid API key.
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.industry_search(query, level=level, request_options=request_options))

    @property
    def with_raw_response(self) -> CompanyWithRawResponse:
        return self._with_raw_response


class AsyncCompany:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCompanyWithRawResponse(client, server, auth)

    async def company_enrichment(
        self, company: str, *, sections: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1CompanyEnrichmentResponse:
        """Retrieve structured company data — firmographics, funding, headcount, web traffic, business model, and
        financials. Specify which sections you need; only requested sections are returned.

        Args:
            company: Company website (e.g. 'https://canva.com') or a company UUID (e.g. '00031n-tesla'). The UUID can be
                obtained from the Company Search API.
            sections: Comma-separated list of sections to return. Copy-paste example:
                ``firmographic,business_model,company_assessment,trust_signal,company_hierarchy,digital_presence,financial_estimate,location,management_profile,product_offering,strategic_signal,customer_profile,industry,technology,funding_detail,mna_and_investment``.
                Note: ``funding_detail`` and ``mna_and_investment`` are available on the subscription and Enterprise
                tier only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Enrichment data returned

        Raises:
            ApiError: Bad request — invalid company identifier. Unauthorized — missing or invalid API key. Forbidden —
                insufficient access for requested section. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.company_enrichment(
                company, sections=sections, request_options=request_options
            ),
        )

    async def company_search(
        self, query: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1CompanySearchResponse:
        """Resolve a company name, website domain, or UUID into a structured company record. This is a free endpoint —
        it does not consume API credits.

        Args:
            query: A company name, website. The backend automatically resolves the input type. Examples:
                https://canva.com, canva
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Search results returned

        Raises:
            ApiError: Bad request — missing or malformed query parameter. Unauthorized — missing or invalid API key.
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.company_search(query, request_options=request_options))

    async def create_company_addition_request(
        self,
        body: CompanyAdditionRequest | CompanyAdditionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1CompanyAdditionRequestsResponse:
        """Submits a company that is not yet in akta.pro's database to be added, returning a request ID to track, or the
        existing company if it is already present. This is a free endpoint — it does not consume API credits.

        Args:
            body: Company addition request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Company addition response

        Raises:
            ApiError: Bad request — invalid parameters. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_company_addition_request(body, request_options=request_options)
        )

    async def get_headcount_trends(
        self, company: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1CompanyHeadcountTrendsResponse:
        """Fetches a company's LinkedIn-sourced headcount data, including total employee count, historical growth
        trends, and a functional breakdown of the workforce.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Headcount trends data returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_headcount_trends(company, request_options=request_options))

    async def get_job_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1CompanyJobsResponse:
        """Fetches live LinkedIn and Indeed job listings for a company, including title, location, description,
        compensation, experience level, and extracted key skills.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of job listings to return.
            offset: Number of listings to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Job posts returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_job_posts(
                company, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_social_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1CompanyPostsResponse:
        """Fetches social media posts published by a company, including content type, text, publish date, paid/repost
        flags, an AI classification, and detailed engagement metrics.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of posts to return.
            offset: Number of posts to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Social posts returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_social_posts(
                company, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_website_traffic(
        self, company: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1CompanyWebsiteTrafficResponse:
        """Fetches a company's website traffic signals, including engagement metrics, historical monthly visit
        estimates, and a breakdown of traffic by acquisition source.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Website traffic data returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_website_traffic(company, request_options=request_options))

    async def industry_search(
        self, query: str, *, level: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1IndustrySearchResponse:
        """Resolves an industry from a free-text query and returns matching industry codes ranked by similarity. This is
        a free endpoint — it does not consume API credits.

        Args:
            query: Free-text industry name or topic to search for. Example: 'warehouse automation'
            level: Restrict results to one or more levels of the industry taxonomy hierarchy. Accepts a single level or
                a comma-separated list of multiple levels. Available values: l1, l2, l3, l4, all. Default is l4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Industry search results returned

        Raises:
            ApiError: Bad request — missing or malformed query parameter. Unauthorized — missing or invalid API key.
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.industry_search(query, level=level, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCompanyWithRawResponse:
        return self._with_raw_response


class CompanyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def company_enrichment(
        self, company: str, *, sections: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyEnrichmentResponse, CompanyEnrichmentErrorBody]:
        """Retrieve structured company data — firmographics, funding, headcount, web traffic, business model, and
        financials. Specify which sections you need; only requested sections are returned.

        Args:
            company: Company website (e.g. 'https://canva.com') or a company UUID (e.g. '00031n-tesla'). The UUID can be
                obtained from the Company Search API.
            sections: Comma-separated list of sections to return. Copy-paste example:
                ``firmographic,business_model,company_assessment,trust_signal,company_hierarchy,digital_presence,financial_estimate,location,management_profile,product_offering,strategic_signal,customer_profile,industry,technology,funding_detail,mna_and_investment``.
                Note: ``funding_detail`` and ``mna_and_investment`` are available on the subscription and Enterprise
                tier only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/enrichment"),
            query_params=[param[str]("company", company), param[str | None]("sections", sections)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyEnrichmentResponse],
            error_mapper=company_enrichment_error_mapper,
            request_options=request_options,
        )

    def company_search(
        self, query: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanySearchResponse, CompanySearchErrorBody]:
        """Resolve a company name, website domain, or UUID into a structured company record. This is a free endpoint —
        it does not consume API credits.

        Args:
            query: A company name, website. The backend automatically resolves the input type. Examples:
                https://canva.com, canva
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/search"),
            query_params=[param[str]("query", query)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanySearchResponse],
            error_mapper=company_search_error_mapper,
            request_options=request_options,
        )

    def create_company_addition_request(
        self,
        body: CompanyAdditionRequest | CompanyAdditionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyAdditionRequestsResponse, CreateCompanyAdditionRequestErrorBody]:
        """Submits a company that is not yet in akta.pro's database to be added, returning a request ID to track, or the
        existing company if it is already present. This is a free endpoint — it does not consume API credits.

        Args:
            body: Company addition request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/company/addition-requests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CompanyAdditionRequest | CompanyAdditionRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyAdditionRequestsResponse],
            error_mapper=create_company_addition_request_error_mapper,
            request_options=request_options,
        )

    def get_headcount_trends(
        self, company: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyHeadcountTrendsResponse, GetHeadcountTrendsErrorBody]:
        """Fetches a company's LinkedIn-sourced headcount data, including total employee count, historical growth
        trends, and a functional breakdown of the workforce.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/headcount-trends"),
            query_params=[param[str]("company", company)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyHeadcountTrendsResponse],
            error_mapper=get_headcount_trends_error_mapper,
            request_options=request_options,
        )

    def get_job_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyJobsResponse, GetJobPostsErrorBody]:
        """Fetches live LinkedIn and Indeed job listings for a company, including title, location, description,
        compensation, experience level, and extracted key skills.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of job listings to return.
            offset: Number of listings to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/jobs"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyJobsResponse],
            error_mapper=get_job_posts_error_mapper,
            request_options=request_options,
        )

    def get_social_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyPostsResponse, GetSocialPostsErrorBody]:
        """Fetches social media posts published by a company, including content type, text, publish date, paid/repost
        flags, an AI classification, and detailed engagement metrics.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of posts to return.
            offset: Number of posts to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/posts"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyPostsResponse],
            error_mapper=get_social_posts_error_mapper,
            request_options=request_options,
        )

    def get_website_traffic(
        self, company: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyWebsiteTrafficResponse, GetWebsiteTrafficErrorBody]:
        """Fetches a company's website traffic signals, including engagement metrics, historical monthly visit
        estimates, and a breakdown of traffic by acquisition source.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/website-traffic"),
            query_params=[param[str]("company", company)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyWebsiteTrafficResponse],
            error_mapper=get_website_traffic_error_mapper,
            request_options=request_options,
        )

    def industry_search(
        self, query: str, *, level: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1IndustrySearchResponse, IndustrySearchErrorBody]:
        """Resolves an industry from a free-text query and returns matching industry codes ranked by similarity. This is
        a free endpoint — it does not consume API credits.

        Args:
            query: Free-text industry name or topic to search for. Example: 'warehouse automation'
            level: Restrict results to one or more levels of the industry taxonomy hierarchy. Accepts a single level or
                a comma-separated list of multiple levels. Available values: l1, l2, l3, l4, all. Default is l4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/industry/search"),
            query_params=[param[str]("query", query), param[str | None]("level", level)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1IndustrySearchResponse],
            error_mapper=industry_search_error_mapper,
            request_options=request_options,
        )


class AsyncCompanyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def company_enrichment(
        self, company: str, *, sections: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyEnrichmentResponse, CompanyEnrichmentErrorBody]:
        """Retrieve structured company data — firmographics, funding, headcount, web traffic, business model, and
        financials. Specify which sections you need; only requested sections are returned.

        Args:
            company: Company website (e.g. 'https://canva.com') or a company UUID (e.g. '00031n-tesla'). The UUID can be
                obtained from the Company Search API.
            sections: Comma-separated list of sections to return. Copy-paste example:
                ``firmographic,business_model,company_assessment,trust_signal,company_hierarchy,digital_presence,financial_estimate,location,management_profile,product_offering,strategic_signal,customer_profile,industry,technology,funding_detail,mna_and_investment``.
                Note: ``funding_detail`` and ``mna_and_investment`` are available on the subscription and Enterprise
                tier only.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/enrichment"),
            query_params=[param[str]("company", company), param[str | None]("sections", sections)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyEnrichmentResponse],
            error_mapper=company_enrichment_error_mapper,
            request_options=request_options,
        )

    async def company_search(
        self, query: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanySearchResponse, CompanySearchErrorBody]:
        """Resolve a company name, website domain, or UUID into a structured company record. This is a free endpoint —
        it does not consume API credits.

        Args:
            query: A company name, website. The backend automatically resolves the input type. Examples:
                https://canva.com, canva
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/search"),
            query_params=[param[str]("query", query)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanySearchResponse],
            error_mapper=company_search_error_mapper,
            request_options=request_options,
        )

    async def create_company_addition_request(
        self,
        body: CompanyAdditionRequest | CompanyAdditionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyAdditionRequestsResponse, CreateCompanyAdditionRequestErrorBody]:
        """Submits a company that is not yet in akta.pro's database to be added, returning a request ID to track, or the
        existing company if it is already present. This is a free endpoint — it does not consume API credits.

        Args:
            body: Company addition request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/company/addition-requests"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CompanyAdditionRequest | CompanyAdditionRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyAdditionRequestsResponse],
            error_mapper=create_company_addition_request_error_mapper,
            request_options=request_options,
        )

    async def get_headcount_trends(
        self, company: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyHeadcountTrendsResponse, GetHeadcountTrendsErrorBody]:
        """Fetches a company's LinkedIn-sourced headcount data, including total employee count, historical growth
        trends, and a functional breakdown of the workforce.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/headcount-trends"),
            query_params=[param[str]("company", company)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyHeadcountTrendsResponse],
            error_mapper=get_headcount_trends_error_mapper,
            request_options=request_options,
        )

    async def get_job_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyJobsResponse, GetJobPostsErrorBody]:
        """Fetches live LinkedIn and Indeed job listings for a company, including title, location, description,
        compensation, experience level, and extracted key skills.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of job listings to return.
            offset: Number of listings to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/jobs"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyJobsResponse],
            error_mapper=get_job_posts_error_mapper,
            request_options=request_options,
        )

    async def get_social_posts(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyPostsResponse, GetSocialPostsErrorBody]:
        """Fetches social media posts published by a company, including content type, text, publish date, paid/repost
        flags, an AI classification, and detailed engagement metrics.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of posts to return.
            offset: Number of posts to skip before returning records.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/posts"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyPostsResponse],
            error_mapper=get_social_posts_error_mapper,
            request_options=request_options,
        )

    async def get_website_traffic(
        self, company: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1CompanyWebsiteTrafficResponse, GetWebsiteTrafficErrorBody]:
        """Fetches a company's website traffic signals, including engagement metrics, historical monthly visit
        estimates, and a breakdown of traffic by acquisition source.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/website-traffic"),
            query_params=[param[str]("company", company)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyWebsiteTrafficResponse],
            error_mapper=get_website_traffic_error_mapper,
            request_options=request_options,
        )

    async def industry_search(
        self, query: str, *, level: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1IndustrySearchResponse, IndustrySearchErrorBody]:
        """Resolves an industry from a free-text query and returns matching industry codes ranked by similarity. This is
        a free endpoint — it does not consume API credits.

        Args:
            query: Free-text industry name or topic to search for. Example: 'warehouse automation'
            level: Restrict results to one or more levels of the industry taxonomy hierarchy. Accepts a single level or
                a comma-separated list of multiple levels. Available values: l1, l2, l3, l4, all. Default is l4.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/industry/search"),
            query_params=[param[str]("query", query), param[str | None]("level", level)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1IndustrySearchResponse],
            error_mapper=industry_search_error_mapper,
            request_options=request_options,
        )
