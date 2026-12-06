from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.company import AsyncCompany
from .apis.list_generation import AsyncListGeneration
from .apis.news import AsyncNews
from .apis.reviews_api import AsyncReviewsApi
from .apis.supporting_ap_is import AsyncSupportingApIs
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAktaProClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAktaProClient(BaseAktaProClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        x_api_key_auth: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AktaProClient/1.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if x_api_key_auth is None:
            x_api_key_auth = os.environ.get("AKTA_PRO_X_API_KEY_AUTH", "").strip() or None
        self._auth = AsyncAuthSchemes(
            x_api_key_auth=(
                AsyncApiKeyHeaderScheme("x-api-key", x_api_key_auth)
                if x_api_key_auth is not None
                else UnconfiguredAuthScheme("x_api_key_auth")
            ),
        )

    @cached_property
    def company(self) -> AsyncCompany:
        return AsyncCompany(self._raw_client, self._server, self._auth)

    @cached_property
    def list_generation(self) -> AsyncListGeneration:
        return AsyncListGeneration(self._raw_client, self._server, self._auth)

    @cached_property
    def news(self) -> AsyncNews:
        return AsyncNews(self._raw_client, self._server, self._auth)

    @cached_property
    def reviews_api(self) -> AsyncReviewsApi:
        return AsyncReviewsApi(self._raw_client, self._server, self._auth)

    @cached_property
    def supporting_ap_is(self) -> AsyncSupportingApIs:
        return AsyncSupportingApIs(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAktaProClient
