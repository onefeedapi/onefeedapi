# 中国社媒数据 API 与 MCP 开发指南

[Postman 请求集合、Activepieces 节点和 Langflow 组件](integrations/) · 默认跳过或本地预览，启用实时请求后才会访问 API。

[English](README.en.md) · [OneFeedAPI](README.md)

用一个具体问题选择工具。找小红书选题从笔记搜索开始，筛选测评达人用星图搜索，整理公众号目录先查账号。下方脚本可在不发送请求的情况下检查搜索条件。

### 只想找公众号文章？

在 [Apify 公众号工具](https://apify.com/onefeedapi/wechat-official-account-articles) 选择 `apify`，输入关键词即可，不用另填 OneFeedAPI Key。搜索返回列表，读取正文要另开一次运行。两次均有结果时，结果费合计 0.06 美元。只想核对参数就保留默认的 `preview`。

已有导出的列表？用[离线样例](https://github.com/onefeedapi/skills/blob/main/START.md)练习区分重复链接、同题报道与独立来源。

## 已有数据，想直接分析？

- [视频号转写时保留原始时间戳](https://github.com/onefeedapi/skills/blob/main/wechat-channels-transcript/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill wechat-channels-transcript`

- [核算抖音星图报价中的额外授权费](https://github.com/onefeedapi/skills/blob/main/xingtu-rate-card/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill xingtu-rate-card`

- [用中位数判断小红书蒲公英达人的典型表现](https://github.com/onefeedapi/skills/blob/main/pgy-case-median/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill pgy-case-median`

[用三组样例离线验算](https://github.com/onefeedapi/skills#readme) · [Creator Desk](https://github.com/onefeedapi/creator-desk)

## 示例与结果核对

在仓库根目录运行。
```sh
python3 examples/search.py xiaohongshu.notes.search demo
```

```text
GET /v1/xiaohongshu/notes/search?query=demo
Preview only. Check the current price and empty-result policy before calling.
```
确认路径后再注册。首次登录时保存密钥，切勿把密钥提交到项目中。

## 相关接口与参数

- [抖音星图达人搜索](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [小红书蒲公英博主搜索](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [抖音视频搜索](https://onefeedapi.com/zh/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [微信公众号账号搜索](https://onefeedapi.com/zh/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [微信搜一搜视频号视频搜索](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [TikTok 视频搜索](https://onefeedapi.com/zh/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [Instagram 用户搜索](https://onefeedapi.com/zh/apis/instagram/users/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [X 帖子搜索](https://onefeedapi.com/zh/apis/x/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [YouTube 视频搜索](https://onefeedapi.com/zh/apis/youtube/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [B站视频搜索](https://onefeedapi.com/zh/apis/bilibili/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [微博实时搜索](https://onefeedapi.com/zh/apis/weibo/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [快手视频搜索](https://onefeedapi.com/zh/apis/kuaishou/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [知乎内容搜索](https://onefeedapi.com/zh/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [Reddit 帖子搜索](https://onefeedapi.com/zh/apis/reddit/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)
- [Meta 广告库搜索](https://onefeedapi.com/zh/apis/meta/ads/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=guide_zh&capability=xiaohongshu.notes.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=guide_zh)
