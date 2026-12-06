from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    Date,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_news_error import GetNewsErrorBody, get_news_error_mapper
from ..models.enums.news_score_list import NewsScoreListOrStr
from ..models.v1_news_response import V1NewsResponse
from ..server.server import Server


class News:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NewsWithRawResponse(client, server, auth)

    def get_news(
        self,
        *,
        company: str | None = None,
        primary_company: str | None = None,
        industry: str | None = None,
        query: str | None = None,
        title: str | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        limit: int | None = 10,
        offset: int | None = 0,
        group_articles: bool | None = None,
        news_score_list: NewsScoreListOrStr | None = None,
        countries: str | None = None,
        blacklisted: str | None = None,
        type_list: str | None = None,
        sentiment_list: str | None = None,
        entity_person_list: str | None = None,
        entity_location_list: str | None = None,
        entity_product_list: str | None = None,
        entity_event_list: str | None = None,
        naics_code_list: str | None = None,
        sic_code_list: str | None = None,
        iptc_code_list: str | None = None,
        iab_code_list: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> V1NewsResponse:
        """Fetch enriched news articles for a company or industry. Each article includes AI-generated summary, full
        text, sentiment, event tags, industry classifications, and resolved company mentions. Results are returned
        synchronously — no polling required.

        Args:
            company: Website (e.g. 'https://canva.com') or company UUID returned by the Company Search API.
            primary_company: Filter to return only articles where the specified company is the primary company featured.
                Cannot be used with the ``company`` parameter.
            industry: Comma separated list of industry codes to filter articles by. Use industry search endpoint to
                fetch the list of industry codes for a given industry topic.
            query: Topic name to search articles. Allows open-ended topic name. Eg. Crude oil price developments
            title: Searches articles based on the title entered.
            start_date: Start of the date range, formatted as YYYY-MM-DD. Non-enterprise plans are limited to a 6-month
                lookback.
            end_date: End of the date range, formatted as YYYY-MM-DD. Default = today.
            limit: Maximum number of news articles to return. Default = 10, Max = 100.
            offset: Number of results to skip before returning records. Use with limit for pagination.
            group_articles: Accepts boolean. True will group similar articles from the same event.
            news_score_list: Filter by news score tier. Accepted values: High, Medium, Low, all. Default = all
            countries: Filters articles based on the country of the event. Comma separated list of ISO country codes.
            blacklisted: Comma separated list of publisher domains to exclude.
            type_list: Filter by news type. Download full list from https://playground.akta.pro/news-tags.csv. Default =
                all.
            sentiment_list: Comma-separated list of sentiments to filter by. Accepted values: positive, negative,
                neutral, all. Default = all. Example: sentiment_list=positive,negative
            entity_person_list: Comma separated list of people names.
            entity_location_list: Comma separated list of locations.
            entity_product_list: Comma separated list of product names.
            entity_event_list: Comma separated list of event names.
            naics_code_list: Comma separated list of NAICS codes.
            sic_code_list: Comma separated list of SIC codes.
            iptc_code_list: Comma separated list of IPTC codes.
            iab_code_list: Comma separated list of IAB codes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            News articles returned

        Raises:
            ApiError: Bad request — invalid parameters. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_news(
                company=company,
                primary_company=primary_company,
                industry=industry,
                query=query,
                title=title,
                start_date=start_date,
                end_date=end_date,
                limit=limit,
                offset=offset,
                group_articles=group_articles,
                news_score_list=news_score_list,
                countries=countries,
                blacklisted=blacklisted,
                type_list=type_list,
                sentiment_list=sentiment_list,
                entity_person_list=entity_person_list,
                entity_location_list=entity_location_list,
                entity_product_list=entity_product_list,
                entity_event_list=entity_event_list,
                naics_code_list=naics_code_list,
                sic_code_list=sic_code_list,
                iptc_code_list=iptc_code_list,
                iab_code_list=iab_code_list,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> NewsWithRawResponse:
        return self._with_raw_response


class AsyncNews:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNewsWithRawResponse(client, server, auth)

    async def get_news(
        self,
        *,
        company: str | None = None,
        primary_company: str | None = None,
        industry: str | None = None,
        query: str | None = None,
        title: str | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        limit: int | None = 10,
        offset: int | None = 0,
        group_articles: bool | None = None,
        news_score_list: NewsScoreListOrStr | None = None,
        countries: str | None = None,
        blacklisted: str | None = None,
        type_list: str | None = None,
        sentiment_list: str | None = None,
        entity_person_list: str | None = None,
        entity_location_list: str | None = None,
        entity_product_list: str | None = None,
        entity_event_list: str | None = None,
        naics_code_list: str | None = None,
        sic_code_list: str | None = None,
        iptc_code_list: str | None = None,
        iab_code_list: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> V1NewsResponse:
        """Fetch enriched news articles for a company or industry. Each article includes AI-generated summary, full
        text, sentiment, event tags, industry classifications, and resolved company mentions. Results are returned
        synchronously — no polling required.

        Args:
            company: Website (e.g. 'https://canva.com') or company UUID returned by the Company Search API.
            primary_company: Filter to return only articles where the specified company is the primary company featured.
                Cannot be used with the ``company`` parameter.
            industry: Comma separated list of industry codes to filter articles by. Use industry search endpoint to
                fetch the list of industry codes for a given industry topic.
            query: Topic name to search articles. Allows open-ended topic name. Eg. Crude oil price developments
            title: Searches articles based on the title entered.
            start_date: Start of the date range, formatted as YYYY-MM-DD. Non-enterprise plans are limited to a 6-month
                lookback.
            end_date: End of the date range, formatted as YYYY-MM-DD. Default = today.
            limit: Maximum number of news articles to return. Default = 10, Max = 100.
            offset: Number of results to skip before returning records. Use with limit for pagination.
            group_articles: Accepts boolean. True will group similar articles from the same event.
            news_score_list: Filter by news score tier. Accepted values: High, Medium, Low, all. Default = all
            countries: Filters articles based on the country of the event. Comma separated list of ISO country codes.
            blacklisted: Comma separated list of publisher domains to exclude.
            type_list: Filter by news type. Download full list from https://playground.akta.pro/news-tags.csv. Default =
                all.
            sentiment_list: Comma-separated list of sentiments to filter by. Accepted values: positive, negative,
                neutral, all. Default = all. Example: sentiment_list=positive,negative
            entity_person_list: Comma separated list of people names.
            entity_location_list: Comma separated list of locations.
            entity_product_list: Comma separated list of product names.
            entity_event_list: Comma separated list of event names.
            naics_code_list: Comma separated list of NAICS codes.
            sic_code_list: Comma separated list of SIC codes.
            iptc_code_list: Comma separated list of IPTC codes.
            iab_code_list: Comma separated list of IAB codes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            News articles returned

        Raises:
            ApiError: Bad request — invalid parameters. Unauthorized — missing or invalid API key. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_news(
                company=company,
                primary_company=primary_company,
                industry=industry,
                query=query,
                title=title,
                start_date=start_date,
                end_date=end_date,
                limit=limit,
                offset=offset,
                group_articles=group_articles,
                news_score_list=news_score_list,
                countries=countries,
                blacklisted=blacklisted,
                type_list=type_list,
                sentiment_list=sentiment_list,
                entity_person_list=entity_person_list,
                entity_location_list=entity_location_list,
                entity_product_list=entity_product_list,
                entity_event_list=entity_event_list,
                naics_code_list=naics_code_list,
                sic_code_list=sic_code_list,
                iptc_code_list=iptc_code_list,
                iab_code_list=iab_code_list,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncNewsWithRawResponse:
        return self._with_raw_response


class NewsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_news(
        self,
        *,
        company: str | None = None,
        primary_company: str | None = None,
        industry: str | None = None,
        query: str | None = None,
        title: str | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        limit: int | None = 10,
        offset: int | None = 0,
        group_articles: bool | None = None,
        news_score_list: NewsScoreListOrStr | None = None,
        countries: str | None = None,
        blacklisted: str | None = None,
        type_list: str | None = None,
        sentiment_list: str | None = None,
        entity_person_list: str | None = None,
        entity_location_list: str | None = None,
        entity_product_list: str | None = None,
        entity_event_list: str | None = None,
        naics_code_list: str | None = None,
        sic_code_list: str | None = None,
        iptc_code_list: str | None = None,
        iab_code_list: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[V1NewsResponse, GetNewsErrorBody]:
        """Fetch enriched news articles for a company or industry. Each article includes AI-generated summary, full
        text, sentiment, event tags, industry classifications, and resolved company mentions. Results are returned
        synchronously — no polling required.

        Args:
            company: Website (e.g. 'https://canva.com') or company UUID returned by the Company Search API.
            primary_company: Filter to return only articles where the specified company is the primary company featured.
                Cannot be used with the ``company`` parameter.
            industry: Comma separated list of industry codes to filter articles by. Use industry search endpoint to
                fetch the list of industry codes for a given industry topic.
            query: Topic name to search articles. Allows open-ended topic name. Eg. Crude oil price developments
            title: Searches articles based on the title entered.
            start_date: Start of the date range, formatted as YYYY-MM-DD. Non-enterprise plans are limited to a 6-month
                lookback.
            end_date: End of the date range, formatted as YYYY-MM-DD. Default = today.
            limit: Maximum number of news articles to return. Default = 10, Max = 100.
            offset: Number of results to skip before returning records. Use with limit for pagination.
            group_articles: Accepts boolean. True will group similar articles from the same event.
            news_score_list: Filter by news score tier. Accepted values: High, Medium, Low, all. Default = all
            countries: Filters articles based on the country of the event. Comma separated list of ISO country codes.
            blacklisted: Comma separated list of publisher domains to exclude.
            type_list: Filter by news type. Download full list from https://playground.akta.pro/news-tags.csv. Default =
                all.
            sentiment_list: Comma-separated list of sentiments to filter by. Accepted values: positive, negative,
                neutral, all. Default = all. Example: sentiment_list=positive,negative
            entity_person_list: Comma separated list of people names.
            entity_location_list: Comma separated list of locations.
            entity_product_list: Comma separated list of product names.
            entity_event_list: Comma separated list of event names.
            naics_code_list: Comma separated list of NAICS codes.
            sic_code_list: Comma separated list of SIC codes.
            iptc_code_list: Comma separated list of IPTC codes.
            iab_code_list: Comma separated list of IAB codes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/news"),
            query_params=[
                param[str | None]("company", company),
                param[str | None]("primary_company", primary_company),
                param[str | None]("industry", industry),
                param[str | None]("query", query),
                param[str | None]("title", title),
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("group_articles", group_articles),
                param[NewsScoreListOrStr | None]("news_score_list", news_score_list),
                param[str | None]("countries", countries),
                param[str | None]("blacklisted", blacklisted),
                param[str | None]("type_list", type_list),
                param[str | None]("sentiment_list", sentiment_list),
                param[str | None]("entity_person_list", entity_person_list),
                param[str | None]("entity_location_list", entity_location_list),
                param[str | None]("entity_product_list", entity_product_list),
                param[str | None]("entity_event_list", entity_event_list),
                param[str | None]("naics_code_list", naics_code_list),
                param[str | None]("sic_code_list", sic_code_list),
                param[str | None]("iptc_code_list", iptc_code_list),
                param[str | None]("iab_code_list", iab_code_list),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=json_decoder[V1NewsResponse],
            error_mapper=get_news_error_mapper,
            request_options=request_options,
        )


class AsyncNewsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_news(
        self,
        *,
        company: str | None = None,
        primary_company: str | None = None,
        industry: str | None = None,
        query: str | None = None,
        title: str | None = None,
        start_date: Date | None = None,
        end_date: Date | None = None,
        limit: int | None = 10,
        offset: int | None = 0,
        group_articles: bool | None = None,
        news_score_list: NewsScoreListOrStr | None = None,
        countries: str | None = None,
        blacklisted: str | None = None,
        type_list: str | None = None,
        sentiment_list: str | None = None,
        entity_person_list: str | None = None,
        entity_location_list: str | None = None,
        entity_product_list: str | None = None,
        entity_event_list: str | None = None,
        naics_code_list: str | None = None,
        sic_code_list: str | None = None,
        iptc_code_list: str | None = None,
        iab_code_list: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[V1NewsResponse, GetNewsErrorBody]:
        """Fetch enriched news articles for a company or industry. Each article includes AI-generated summary, full
        text, sentiment, event tags, industry classifications, and resolved company mentions. Results are returned
        synchronously — no polling required.

        Args:
            company: Website (e.g. 'https://canva.com') or company UUID returned by the Company Search API.
            primary_company: Filter to return only articles where the specified company is the primary company featured.
                Cannot be used with the ``company`` parameter.
            industry: Comma separated list of industry codes to filter articles by. Use industry search endpoint to
                fetch the list of industry codes for a given industry topic.
            query: Topic name to search articles. Allows open-ended topic name. Eg. Crude oil price developments
            title: Searches articles based on the title entered.
            start_date: Start of the date range, formatted as YYYY-MM-DD. Non-enterprise plans are limited to a 6-month
                lookback.
            end_date: End of the date range, formatted as YYYY-MM-DD. Default = today.
            limit: Maximum number of news articles to return. Default = 10, Max = 100.
            offset: Number of results to skip before returning records. Use with limit for pagination.
            group_articles: Accepts boolean. True will group similar articles from the same event.
            news_score_list: Filter by news score tier. Accepted values: High, Medium, Low, all. Default = all
            countries: Filters articles based on the country of the event. Comma separated list of ISO country codes.
            blacklisted: Comma separated list of publisher domains to exclude.
            type_list: Filter by news type. Download full list from https://playground.akta.pro/news-tags.csv. Default =
                all.
            sentiment_list: Comma-separated list of sentiments to filter by. Accepted values: positive, negative,
                neutral, all. Default = all. Example: sentiment_list=positive,negative
            entity_person_list: Comma separated list of people names.
            entity_location_list: Comma separated list of locations.
            entity_product_list: Comma separated list of product names.
            entity_event_list: Comma separated list of event names.
            naics_code_list: Comma separated list of NAICS codes.
            sic_code_list: Comma separated list of SIC codes.
            iptc_code_list: Comma separated list of IPTC codes.
            iab_code_list: Comma separated list of IAB codes.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/news"),
            query_params=[
                param[str | None]("company", company),
                param[str | None]("primary_company", primary_company),
                param[str | None]("industry", industry),
                param[str | None]("query", query),
                param[str | None]("title", title),
                param[Date | None]("start_date", start_date),
                param[Date | None]("end_date", end_date),
                param[int | None]("limit", limit),
                param[int | None]("offset", offset),
                param[bool | None]("group_articles", group_articles),
                param[NewsScoreListOrStr | None]("news_score_list", news_score_list),
                param[str | None]("countries", countries),
                param[str | None]("blacklisted", blacklisted),
                param[str | None]("type_list", type_list),
                param[str | None]("sentiment_list", sentiment_list),
                param[str | None]("entity_person_list", entity_person_list),
                param[str | None]("entity_location_list", entity_location_list),
                param[str | None]("entity_product_list", entity_product_list),
                param[str | None]("entity_event_list", entity_event_list),
                param[str | None]("naics_code_list", naics_code_list),
                param[str | None]("sic_code_list", sic_code_list),
                param[str | None]("iptc_code_list", iptc_code_list),
                param[str | None]("iab_code_list", iab_code_list),
            ],
            auth_scheme=self._auth.x_api_key_auth,
            decoder=async_json_decoder[V1NewsResponse],
            error_mapper=get_news_error_mapper,
            request_options=request_options,
        )
