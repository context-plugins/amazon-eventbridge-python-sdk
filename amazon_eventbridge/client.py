from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.api_destination_api import ApiDestinationApi
from .apis.archives import Archives
from .apis.connection_api import ConnectionApi
from .apis.endpoint_api import EndpointApi
from .apis.event_bus_api import EventBusApi
from .apis.event_buses import EventBuses
from .apis.events import Events
from .apis.operations import Operations
from .apis.partner_event_source_api import PartnerEventSourceApi
from .apis.replay_api import ReplayApi
from .apis.rules import Rules
from .apis.targets import Targets
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonEventbridgeClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonEventbridgeClient(BaseAmazonEventbridgeClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def api_destination_api(self) -> ApiDestinationApi:
        return ApiDestinationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def archives(self) -> Archives:
        return Archives(self._raw_client, self._server, self._auth)

    @cached_property
    def connection_api(self) -> ConnectionApi:
        return ConnectionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def endpoint_api(self) -> EndpointApi:
        return EndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_bus_api(self) -> EventBusApi:
        return EventBusApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_buses(self) -> EventBuses:
        return EventBuses(self._raw_client, self._server, self._auth)

    @cached_property
    def events(self) -> Events:
        return Events(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def partner_event_source_api(self) -> PartnerEventSourceApi:
        return PartnerEventSourceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def replay_api(self) -> ReplayApi:
        return ReplayApi(self._raw_client, self._server, self._auth)

    @cached_property
    def rules(self) -> Rules:
        return Rules(self._raw_client, self._server, self._auth)

    @cached_property
    def targets(self) -> Targets:
        return Targets(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonEventbridgeClient
