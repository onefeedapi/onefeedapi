# Social data APIs and MCP for Chinese platforms

[Postman, Activepieces and Langflow](integrations/) · Preview searches before enabling live requests.

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

Choose the source for the decision at hand. Use RedNote for note discovery, Xingtu for a creator shortlist and WeChat account search to identify a publisher. Preview the query locally before fetching anything.

### Find WeChat coverage without a separate API key

Open [WeChat Article Search](https://apify.com/onefeedapi/wechat-official-account-articles) and choose `apify`. A keyword search returns a list. Reading the full text of one article takes a second run. Each non-empty result costs $0.03 in result fees. Apify platform fees may apply. Keep `preview` selected to check parameters without retrieving articles.

Already have a CSV? [Try the offline coverage exercise](https://github.com/onefeedapi/skills/blob/main/START.md) to separate duplicate links from genuinely distinct reporting.

## Already have the data?

- [Keep timestamps in a WeChat Channels transcript](https://github.com/onefeedapi/skills/blob/main/wechat-channels-transcript/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill wechat-channels-transcript`

- [Include usage rights in a Douyin Xingtu quote](https://github.com/onefeedapi/skills/blob/main/xingtu-rate-card/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill xingtu-rate-card`

- [Check typical RedNote Pugongying performance with the median](https://github.com/onefeedapi/skills/blob/main/pgy-case-median/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill pgy-case-median`

[Check three worked examples offline](https://github.com/onefeedapi/skills#readme) · [Creator Desk](https://github.com/onefeedapi/creator-desk)

## Try the example and check the result

Run from the repository root.
```sh
python3 examples/search.py xiaohongshu.notes.search demo
```

```text
GET /v1/xiaohongshu/notes/search?query=demo
Preview only. Check the current price and empty-result policy before calling.
```
Check the path before signing up. Save the first key privately and keep it out of source control.

## Endpoint reference

- [Douyin Xingtu creator search](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Xiaohongshu PGY creator search](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Douyin video search](https://onefeedapi.com/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [WeChat Official Account name search](https://onefeedapi.com/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [WeChat Channels video search](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [TikTok video search](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Instagram user search](https://onefeedapi.com/apis/instagram/users/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [X post search](https://onefeedapi.com/apis/x/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [YouTube video search](https://onefeedapi.com/apis/youtube/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Bilibili video search](https://onefeedapi.com/apis/bilibili/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Weibo realtime search](https://onefeedapi.com/apis/weibo/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Kuaishou video search](https://onefeedapi.com/apis/kuaishou/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Zhihu content search](https://onefeedapi.com/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Reddit post search](https://onefeedapi.com/apis/reddit/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)
- [Meta Ad Library search](https://onefeedapi.com/apis/meta/ads/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=guide_en&capability=xiaohongshu.notes.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=guide_en)
