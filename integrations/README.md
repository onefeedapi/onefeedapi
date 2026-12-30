# Search Chinese social data with OneFeedAPI

A brand mention on RedNote is a note. A Douyin search returns videos. A WeChat publisher search identifies an account, so a name match alone cannot establish article coverage.

Try one query, such as 跑步, before expanding your workflow. Keep the original platform, source identifiers and links with each result. Review the [current price](https://onefeedapi.com/pricing/) before enabling live mode. A price cap applies to **one request**. Disable automatic retries and limit pages separately.

## Postman

[Import the collection](https://raw.githubusercontent.com/onefeedapi/onefeedapi/main/integrations/postman/OneFeedAPI.postman_collection.json) in a current Postman client with scripts enabled and support for pm.execution.skipRequest. All six requests skip by default. Create a private environment with these local values.

| Variable | Value |
| --- | --- |
| ONEFEEDAPI_KEY | A dedicated secret, never a shared value |
| SEARCH_QUERY | A public term or publisher name |
| MAX_PRICE_USD | Your positive decimal limit, up to six decimal places |
| LIVE_OPERATION | Exact request name, e.g. xiaohongshu.notes.search |

Choose Send once and clear LIVE_OPERATION afterwards. A collection run with the selector set will execute that request. Never export the environment. For an offline regression check, install newman 6.2.3 locally and run `node postman/offline.cjs`. The test rewrites every request to loopback.

## Activepieces

In [activepieces](activepieces), run `npm install --ignore-scripts`, `npm test` and `npm pack` with Node 22. Upload the resulting tarball to an instance that supports custom pieces. Choose Search RedNote notes, Search Douyin videos or Find WeChat Official Accounts. Set up the secret connection, choose a query and price ceiling, and leave live execution off for the preview. In a live flow, inspect the returned data before mapping fields to a spreadsheet.

## Langflow

In [langflow](langflow), install the bundle with `python -m pip install .` in the Langflow environment and restart it with extension discovery enabled. Tested with lfx 1.14.1 on Python 3.12. Alternatively, paste [the component](langflow/src/lfx_onefeedapi/components/onefeedapi/search.py) into the custom component editor. Connect Result to a data viewer. The default preview needs no API key. To run live, add your secret to the key input and explicitly enable live requests. Run `python -m unittest test_search` for a mocked check.

These are brand-maintained integrations. Marketplace availability depends on each platform.
