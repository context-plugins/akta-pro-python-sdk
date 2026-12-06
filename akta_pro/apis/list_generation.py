from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.generate_company_list_error import GenerateCompanyListErrorBody, generate_company_list_error_mapper
from ..models.list_generation_request import ListGenerationRequest, ListGenerationRequestDict
from ..models.list_generation_response import ListGenerationResponse
from ..models.translate_query_request import TranslateQueryRequest, TranslateQueryRequestDict
from ..models.translate_query_response import TranslateQueryResponse
from ..server.server import Server


class ListGeneration:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListGenerationWithRawResponse(client, server, auth)

    def generate_company_list(
        self,
        body: ListGenerationRequest | ListGenerationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGenerationResponse:
        """Build targeted company lists using structured filters or natural language queries, with optional data
        enrichment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Invalid request ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.generate_company_list(body, request_options=request_options))

    def translate_query(
        self,
        body: TranslateQueryRequest | TranslateQueryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TranslateQueryResponse:
        """Converts natural language queries into structured filter conditions for the List Generation API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.translate_query(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListGenerationWithRawResponse:
        return self._with_raw_response


class AsyncListGeneration:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListGenerationWithRawResponse(client, server, auth)

    async def generate_company_list(
        self,
        body: ListGenerationRequest | ListGenerationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGenerationResponse:
        """Build targeted company lists using structured filters or natural language queries, with optional data
        enrichment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Invalid request ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.generate_company_list(body, request_options=request_options))

    async def translate_query(
        self,
        body: TranslateQueryRequest | TranslateQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TranslateQueryResponse:
        """Converts natural language queries into structured filter conditions for the List Generation API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.translate_query(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListGenerationWithRawResponse:
        return self._with_raw_response


class ListGenerationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def generate_company_list(
        self,
        body: ListGenerationRequest | ListGenerationRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGenerationResponse, GenerateCompanyListErrorBody]:
        """Build targeted company lists using structured filters or natural language queries, with optional data
        enrichment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/list/generate/companies/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListGenerationRequest | ListGenerationRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[ListGenerationResponse],
            error_mapper=generate_company_list_error_mapper,
            request_options=request_options,
        )

    def translate_query(
        self,
        body: TranslateQueryRequest | TranslateQueryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TranslateQueryResponse, RawError]:
        """Converts natural language queries into structured filter conditions for the List Generation API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/list/filter-builder/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TranslateQueryRequest | TranslateQueryRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[TranslateQueryResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncListGenerationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def generate_company_list(
        self,
        body: ListGenerationRequest | ListGenerationRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGenerationResponse, GenerateCompanyListErrorBody]:
        """Build targeted company lists using structured filters or natural language queries, with optional data
        enrichment.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/list/generate/companies/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListGenerationRequest | ListGenerationRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[ListGenerationResponse],
            error_mapper=generate_company_list_error_mapper,
            request_options=request_options,
        )

    async def translate_query(
        self,
        body: TranslateQueryRequest | TranslateQueryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TranslateQueryResponse, RawError]:
        """Converts natural language queries into structured filter conditions for the List Generation API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/list/filter-builder/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TranslateQueryRequest | TranslateQueryRequestDict](body),
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[TranslateQueryResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
