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
from ..errors.get_request_status_error import GetRequestStatusErrorBody, get_request_status_error_mapper
from ..models.v1_status_response import V1StatusResponse
from ..server.server import Server


class SupportingApIs:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SupportingApIsWithRawResponse(client, server, auth)

    def get_request_status(
        self, request_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> V1StatusResponse:
        """Returns the current status of an asynchronous request, such as a company addition request, by its request ID.
        This is a free endpoint — it does not consume API credits.

        Args:
            request_id: The unique identifier of the request to check, returned when the original request was submitted.
                Example: 2db01b38-5c81-4b3f-b76d-8b36aeed603b
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Status response

        Raises:
            ApiError: Bad request — invalid request ID. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_request_status(request_id, request_options=request_options))

    @property
    def with_raw_response(self) -> SupportingApIsWithRawResponse:
        return self._with_raw_response


class AsyncSupportingApIs:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSupportingApIsWithRawResponse(client, server, auth)

    async def get_request_status(
        self, request_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> V1StatusResponse:
        """Returns the current status of an asynchronous request, such as a company addition request, by its request ID.
        This is a free endpoint — it does not consume API credits.

        Args:
            request_id: The unique identifier of the request to check, returned when the original request was submitted.
                Example: 2db01b38-5c81-4b3f-b76d-8b36aeed603b
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Status response

        Raises:
            ApiError: Bad request — invalid request ID. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_request_status(request_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSupportingApIsWithRawResponse:
        return self._with_raw_response


class SupportingApIsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_request_status(
        self, request_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[V1StatusResponse, GetRequestStatusErrorBody]:
        """Returns the current status of an asynchronous request, such as a company addition request, by its request ID.
        This is a free endpoint — it does not consume API credits.

        Args:
            request_id: The unique identifier of the request to check, returned when the original request was submitted.
                Example: 2db01b38-5c81-4b3f-b76d-8b36aeed603b
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/status/{request_id}"),
            path_params=[param[str]("request_id", request_id)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1StatusResponse],
            error_mapper=get_request_status_error_mapper,
            request_options=request_options,
        )


class AsyncSupportingApIsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_request_status(
        self, request_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[V1StatusResponse, GetRequestStatusErrorBody]:
        """Returns the current status of an asynchronous request, such as a company addition request, by its request ID.
        This is a free endpoint — it does not consume API credits.

        Args:
            request_id: The unique identifier of the request to check, returned when the original request was submitted.
                Example: 2db01b38-5c81-4b3f-b76d-8b36aeed603b
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/status/{request_id}"),
            path_params=[param[str]("request_id", request_id)],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1StatusResponse],
            error_mapper=get_request_status_error_mapper,
            request_options=request_options,
        )
