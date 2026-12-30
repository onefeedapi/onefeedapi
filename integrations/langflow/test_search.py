import unittest
from unittest.mock import patch

import httpx
from lfx_onefeedapi import OneFeedSearch


class Offline(unittest.IsolatedAsyncioTestCase):
    @patch("httpx.AsyncClient.get")
    async def test_routes(self, get):
        for source, path in OneFeedSearch.routes.items():
            component = OneFeedSearch()
            component.set(source=source, query="茶 & tea", cap="0.03", live=False, api_key="TEST_ONLY")
            result = await component.search()
            self.assertTrue(result.data["preview"])
            self.assertNotIn("TEST_ONLY", str(result))
            get.assert_not_called()
            component.set(live=True, cap="0")
            with self.assertRaises(ValueError):
                await component.search()
            get.assert_not_called()
            component.set(cap="0.03")
            get.return_value = httpx.Response(200, json={"data": {"items":[]}})
            self.assertEqual((await component.search()).data["data"]["items"], [])
            get.assert_awaited_once_with("https://onefeedapi.com"+path, params={"query":"茶 & tea"},
                                         headers={"Authorization":"Bearer TEST_ONLY","X-Max-Price":"0.03"})
            get.return_value = httpx.Response(502)
            with self.assertRaisesRegex(ValueError, "502"):
                await component.search()
            get.reset_mock()
