from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_destination_api import AsyncApiDestinationApi
from .apis.archives import AsyncArchives
from .apis.connection_api import AsyncConnectionApi
from .apis.endpoint_api import AsyncEndpointApi
from .apis.event_bus_api import AsyncEventBusApi
from .apis.event_buses import AsyncEventBuses
from .apis.events import AsyncEvents
from .apis.operations import AsyncOperations
from .apis.partner_event_source_api import AsyncPartnerEventSourceApi
from .apis.replay_api import AsyncReplayApi
from .apis.rules import AsyncRules
from .apis.targets import AsyncTargets
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEventbridgeClient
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


class AsyncAmazonEventbridgeClient(BaseAmazonEventbridgeClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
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
                param[str]("User-Agent", "AmazonEventbridgeClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_EVENTBRIDGE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def api_destination_api(self) -> AsyncApiDestinationApi:
        return AsyncApiDestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def archives(self) -> AsyncArchives:
        return AsyncArchives(self._raw_client, self._server, self._auth)

    @cached_property
    def connection_api(self) -> AsyncConnectionApi:
        return AsyncConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoint_api(self) -> AsyncEndpointApi:
        return AsyncEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_bus_api(self) -> AsyncEventBusApi:
        return AsyncEventBusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_buses(self) -> AsyncEventBuses:
        return AsyncEventBuses(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> AsyncEvents:
        return AsyncEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def partner_event_source_api(self) -> AsyncPartnerEventSourceApi:
        return AsyncPartnerEventSourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replay_api(self) -> AsyncReplayApi:
        return AsyncReplayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> AsyncRules:
        return AsyncRules(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> AsyncTargets:
        return AsyncTargets(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonEventbridgeClient
