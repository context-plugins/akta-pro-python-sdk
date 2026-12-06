from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_employee_reviews_error import GetEmployeeReviewsErrorBody, get_employee_reviews_error_mapper
from ..errors.get_product_reviews_error import GetProductReviewsErrorBody, get_product_reviews_error_mapper
from ..models.v1_company_employee_reviews_response import V1CompanyEmployeeReviewsResponse
from ..models.v1_company_product_reviews_response import V1CompanyProductReviewsResponse
from ..server.server import Server


class ReviewsApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ReviewsApiWithRawResponse(client, server, auth)

    def get_employee_reviews(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1CompanyEmployeeReviewsResponse:
        """Fetch a company's employee review data including overall ratings, dimension-level ratings (culture, work-life
        balance, senior management and more) and individual employee reviews. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of reviews to return.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Employee reviews returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_employee_reviews(
                company, limit=limit, offset=offset, request_options=request_options
            ),
        )

    def get_product_reviews(
        self,
        company: str,
        *,
        products: list[str] | None = None,
        limit: int | None = 0,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1CompanyProductReviewsResponse:
        """Fetches a company's product catalog and detailed reviews per product including ratings, star distribution,
        pros, cons, pricing and individual review content. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            products: List of product_id values to fetch reviews for. Pass the parameter multiple times to request more
                than one product. If omitted, the response returns the product list only.
            limit: Maximum number of reviews to return per product. Only applies when products is provided.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Product reviews returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_product_reviews(
                company, products=products, limit=limit, offset=offset, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ReviewsApiWithRawResponse:
        return self._with_raw_response


class AsyncReviewsApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncReviewsApiWithRawResponse(client, server, auth)

    async def get_employee_reviews(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1CompanyEmployeeReviewsResponse:
        """Fetch a company's employee review data including overall ratings, dimension-level ratings (culture, work-life
        balance, senior management and more) and individual employee reviews. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of reviews to return.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Employee reviews returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_employee_reviews(
                company, limit=limit, offset=offset, request_options=request_options
            ),
        )

    async def get_product_reviews(
        self,
        company: str,
        *,
        products: list[str] | None = None,
        limit: int | None = 0,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1CompanyProductReviewsResponse:
        """Fetches a company's product catalog and detailed reviews per product including ratings, star distribution,
        pros, cons, pricing and individual review content. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            products: List of product_id values to fetch reviews for. Pass the parameter multiple times to request more
                than one product. If omitted, the response returns the product list only.
            limit: Maximum number of reviews to return per product. Only applies when products is provided.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Product reviews returned

        Raises:
            ApiError: Unauthorized — missing or invalid API key. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_product_reviews(
                company, products=products, limit=limit, offset=offset, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncReviewsApiWithRawResponse:
        return self._with_raw_response


class ReviewsApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_employee_reviews(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyEmployeeReviewsResponse, GetEmployeeReviewsErrorBody]:
        """Fetch a company's employee review data including overall ratings, dimension-level ratings (culture, work-life
        balance, senior management and more) and individual employee reviews. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of reviews to return.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/employee-reviews"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyEmployeeReviewsResponse],
            error_mapper=get_employee_reviews_error_mapper,
            request_options=request_options,
        )

    def get_product_reviews(
        self,
        company: str,
        *,
        products: list[str] | None = None,
        limit: int | None = 0,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyProductReviewsResponse, GetProductReviewsErrorBody]:
        """Fetches a company's product catalog and detailed reviews per product including ratings, star distribution,
        pros, cons, pricing and individual review content. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            products: List of product_id values to fetch reviews for. Pass the parameter multiple times to request more
                than one product. If omitted, the response returns the product list only.
            limit: Maximum number of reviews to return per product. Only applies when products is provided.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/product-reviews"),
            query_params=[
                param[str]("company", company),
                param[list[str] | None]("products", products),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1CompanyProductReviewsResponse],
            error_mapper=get_product_reviews_error_mapper,
            request_options=request_options,
        )


class AsyncReviewsApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_employee_reviews(
        self,
        company: str,
        *,
        limit: int | None = 10,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyEmployeeReviewsResponse, GetEmployeeReviewsErrorBody]:
        """Fetch a company's employee review data including overall ratings, dimension-level ratings (culture, work-life
        balance, senior management and more) and individual employee reviews. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            limit: Maximum number of reviews to return.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/employee-reviews"),
            query_params=[
                param[str]("company", company),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyEmployeeReviewsResponse],
            error_mapper=get_employee_reviews_error_mapper,
            request_options=request_options,
        )

    async def get_product_reviews(
        self,
        company: str,
        *,
        products: list[str] | None = None,
        limit: int | None = 0,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1CompanyProductReviewsResponse, GetProductReviewsErrorBody]:
        """Fetches a company's product catalog and detailed reviews per product including ratings, star distribution,
        pros, cons, pricing and individual review content. Results are returned in the API response.

        Args:
            company: Company website (e.g. 'canva.com') or a company UUID. The UUID can be obtained from the Company
                Search API.
            products: List of product_id values to fetch reviews for. Pass the parameter multiple times to request more
                than one product. If omitted, the response returns the product list only.
            limit: Maximum number of reviews to return per product. Only applies when products is provided.
            offset: Number of reviews to skip before returning records. Use with limit for pagination.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/company/product-reviews"),
            query_params=[
                param[str]("company", company),
                param[list[str] | None]("products", products),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1CompanyProductReviewsResponse],
            error_mapper=get_product_reviews_error_mapper,
            request_options=request_options,
        )
