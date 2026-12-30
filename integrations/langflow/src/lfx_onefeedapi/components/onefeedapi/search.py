import re
from decimal import Decimal

import httpx
from lfx.custom.custom_component.component import Component
from lfx.io import BoolInput, DropdownInput, Output, SecretStrInput, StrInput
from lfx.schema import Data


class OneFeedSearch(Component):
    display_name = "OneFeedAPI Search"
    name = "OneFeedSearch"
    description = "Preview locally or fetch a single page with a per-call spending limit."
    icon = "Search"
    documentation = "https://onefeedapi.com/apis/"
    routes = {
        "RedNote notes": "/v1/xiaohongshu/notes/search",
        "Douyin videos": "/v1/douyin/videos/search",
        "WeChat publishers": "/v1/wechat_mp/accounts/search",
    }
    inputs = [
        DropdownInput(name="source", display_name="Source", options=list(routes), value="RedNote notes"),
        StrInput(name="query", display_name="Search terms", required=True),
        StrInput(name="cap", display_name="Maximum USD per request", required=True),
        SecretStrInput(name="api_key", display_name="OneFeedAPI key", required=False),
        BoolInput(name="live", display_name="Run a live request (may incur charges)", value=False),
    ]
    outputs = [Output(name="result", display_name="Result", method="search")]

    async def search(self) -> Data:
        query = self.query.strip()
        cap = self.cap.strip()
        if not query or not re.fullmatch(r"(0|[1-9][0-9]*)(\.[0-9]{1,6})?", cap) or Decimal(cap) <= 0:
            raise ValueError("Enter search terms and a positive USD limit with up to six decimal places.")
        url = "https://onefeedapi.com" + self.routes[self.source]
        if self.live is not True:
            return Data(data={"preview": True, "url": url, "query": query, "max_price": cap})
        if not self.api_key:
            raise ValueError("A OneFeedAPI key is required for live requests.")
        headers = {"Authorization": f"Bearer {self.api_key}", "X-Max-Price": cap}
        async with httpx.AsyncClient(timeout=60, follow_redirects=False) as client:
            response = await client.get(url, params={"query": query}, headers=headers)
        if not response.is_success:
            raise ValueError(f"OneFeedAPI returned HTTP {response.status_code}")
        body = response.json()
        if not isinstance(body, dict) or body.get("data") is None:
            raise ValueError("Missing response data")
        return Data(data=body)
