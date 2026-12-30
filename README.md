# OneFeedAPI

[Postman, Activepieces and Langflow](integrations/) · Preview searches before enabling live requests.

OneFeedAPI 提供小红书笔记搜索、抖音热榜和微信公众号文章查询等 296 项接口，覆盖 22 个平台。可先查看[实时价格](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi)，再决定是否调用。请求失败不扣费。成功返回空列表可能计费，批量任务按成功子请求结算。

Search RedNote notes, check Douyin trends or retrieve WeChat articles across 22 platforms and 296 operations. Check [live prices](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) before making a request. Failed requests are free. Successful empty pages can cost credits. Batch jobs charge only for successful components.

**中国社媒数据 API 与 MCP 开发指南 · Social data APIs and MCP for Chinese platforms**

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=readme_zh&capability=xiaohongshu.notes.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=readme_en&capability=xiaohongshu.notes.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=readme_en)

用一个具体问题选择工具。找小红书选题从笔记搜索开始，筛选测评达人用星图搜索，整理公众号目录先查账号。下方脚本可在不发送请求的情况下检查搜索条件。

Choose the source for the decision at hand. Use RedNote for note discovery, Xingtu for a creator shortlist and WeChat account search to identify a publisher. Preview the query locally before fetching anything.

### 在 Apify 上按任务选工具 · Choose an Apify Actor

| 手上的信息 · Start with | 工具 · Actor | 结果 · Output |
| --- | --- | --- |
| 关键词 · Keyword | [小红书笔记搜索 · RedNote search](https://apify.com/onefeedapi/xiaohongshu-note-search) | 笔记列表 · Matching notes |
| 笔记 ID · Note ID | [小红书评论导出 · RedNote comments](https://apify.com/onefeedapi/xiaohongshu-comment-export) | 评论表 · CSV or JSON |
| 想看今天的热门话题 · No keyword yet | [抖音热榜 · Douyin trends](https://apify.com/onefeedapi/douyin-trends) | 话题排名 · Ranked topics |
| 视频 ID · Video ID | [抖音视频信息 · Douyin video](https://apify.com/onefeedapi/douyin-video-media-links) | 视频信息和媒体链接 · Metadata and media links |
| 关键词或文章链接 · Keyword or article URL | [公众号文章 · WeChat articles](https://apify.com/onefeedapi/wechat-official-account-articles) | 按关键词找文章，按链接读正文 · Search by keyword or read by URL |

以公众号为例，保留 `preview` 可先看报价。选 `apify` 后无需另填 OneFeedAPI Key。搜索一次再读取一篇正文需运行两次，两次均有结果时共收 0.06 美元结果费。Apify 可能另收平台费，预览也可能产生平台费。

For WeChat, check the price in `preview` or select `apify` to use Apify billing without a OneFeedAPI key. One search and one article lookup take two runs. If both return data, the result fees total $0.06. Apify platform fees may apply even in preview.

[已有 CSV？离线练习去重 · Check duplicate coverage offline](https://github.com/onefeedapi/skills/blob/main/START.md) · [查看示例任务 · Browse example tasks](https://github.com/onefeedapi/onefeedapi-apify#apify-example-tasks)

<details>
<summary>按功能查看接口文档 · Endpoint reference</summary>

| 中文接口文档 | API reference |
|---|---|
| [抖音星图达人搜索](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Douyin Xingtu creator search](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [小红书蒲公英博主搜索](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Xiaohongshu PGY creator search](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [抖音视频搜索](https://onefeedapi.com/zh/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Douyin video search](https://onefeedapi.com/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [微信公众号账号搜索](https://onefeedapi.com/zh/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [WeChat Official Account name search](https://onefeedapi.com/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [微信搜一搜视频号视频搜索](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [WeChat Channels video search](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [TikTok 视频搜索](https://onefeedapi.com/zh/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [TikTok video search](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [Instagram 用户搜索](https://onefeedapi.com/zh/apis/instagram/users/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Instagram user search](https://onefeedapi.com/apis/instagram/users/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [X 帖子搜索](https://onefeedapi.com/zh/apis/x/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [X post search](https://onefeedapi.com/apis/x/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [YouTube 视频搜索](https://onefeedapi.com/zh/apis/youtube/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [YouTube video search](https://onefeedapi.com/apis/youtube/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [B站视频搜索](https://onefeedapi.com/zh/apis/bilibili/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Bilibili video search](https://onefeedapi.com/apis/bilibili/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [微博实时搜索](https://onefeedapi.com/zh/apis/weibo/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Weibo realtime search](https://onefeedapi.com/apis/weibo/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [快手视频搜索](https://onefeedapi.com/zh/apis/kuaishou/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Kuaishou video search](https://onefeedapi.com/apis/kuaishou/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [知乎内容搜索](https://onefeedapi.com/zh/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Zhihu content search](https://onefeedapi.com/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [Reddit 帖子搜索](https://onefeedapi.com/zh/apis/reddit/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Reddit post search](https://onefeedapi.com/apis/reddit/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |
| [Meta 广告库搜索](https://onefeedapi.com/zh/apis/meta/ads/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_zh) | [Meta Ad Library search](https://onefeedapi.com/apis/meta/ads/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=reference_en) |

</details>

<img src="https://raw.githubusercontent.com/onefeedapi/onefeedapi/main/logo.svg" alt="OneFeedAPI" width="64" height="64">

**Social data for developers and AI agents · 社交平台数据 API 与 MCP**

Research creators, compare brand mentions and explore public posts across Douyin, Xiaohongshu, WeChat, TikTok, X and more. Use the same API for scripts and AI workflows.

[Explore the API](https://onefeedapi.com/apis/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [中文首页](https://onefeedapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [Connect MCP](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi)

[Python SDK on PyPI](https://pypi.org/project/onefeedapi/) · [Glama MCP connector](https://glama.ai/mcp/connectors/io.github.onefeedapi/onefeedapi-mcp)

```sh
python -m pip install onefeedapi
```

## 已有数据，想直接分析？ · Already have the data?

[按任务选一个技能 · Choose one of 47 workflows](https://github.com/onefeedapi/skills/blob/main/FIELD-GUIDE.md) · [离线样例 / Sample inputs](https://github.com/onefeedapi/agent-integrations/tree/main/workbuddy/examples)

拿到的是逐字稿、达人报价，还是历史投放成本？分别用同一个样例核对片段时长、报价差额或 CPM 变化。只分析粘贴的数据时，先关闭外部工具。

Choose a task before installing. For example, compare CPM from 80 to 100 for one creator. Expect +25%. If the first value is zero, report only the difference. Disable external tools for saved samples.


- [视频号转写时保留原始时间戳 · Keep timestamps in a WeChat Channels transcript](https://github.com/onefeedapi/skills/blob/main/wechat-channels-transcript/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill wechat-channels-transcript`

- [核算抖音星图报价中的额外授权费 · Include usage rights in a Douyin Xingtu quote](https://github.com/onefeedapi/skills/blob/main/xingtu-rate-card/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill xingtu-rate-card`

- [用中位数判断小红书蒲公英达人的典型表现 · Check typical RedNote Pugongying performance with the median](https://github.com/onefeedapi/skills/blob/main/pgy-case-median/SKILL.md)<br>
  `npx skills add onefeedapi/skills --skill pgy-case-median`

[用三组样例离线验算 · Check three worked examples offline](https://github.com/onefeedapi/skills#readme) · [Creator Desk](https://github.com/onefeedapi/creator-desk)

## 按任务开始 · Choose a workflow

| 任务 | 免费起步 · Start without a key | 工具 |
|---|---|---|
| 视频号转文字 · WeChat Channels | [预览 SRT 与逐字稿](https://onefeedapi.com/zh/tools/wechat-channels-transcript/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-mcp) | [MCP](https://github.com/onefeedapi/wechat-channels-mcp) · [CLI](https://github.com/onefeedapi/wechat-channels-api) |
| 小红书笔记与评论 · RedNote | [检查接口和价格](guides/rednote-mcp.md) | [MCP](https://github.com/onefeedapi/xiaohongshu-mcp) · [CSV / JSON](https://github.com/onefeedapi/xiaohongshu-comment-export) |
| 公众号文章目录 · WeChat Official Accounts | [试跑离线样例](guides/wechat.md) | [CSV / Markdown](https://github.com/onefeedapi/wechat-article-export) |

Start with an offline demo or a free schema lookup. Live data requires an API key and a spending limit. 失败请求不扣费，成功返回空列表可能计费，查询前请核对价格。

## AI agent integrations · 智能体接入

[Claude Code](https://github.com/onefeedapi/claude-onefeedapi) · [Codex](https://github.com/onefeedapi/codex-onefeedapi) · [n8n community node](https://github.com/onefeedapi/n8n-nodes-onefeedapi/releases/latest) · [LangChain Python wheel](https://github.com/onefeedapi/langchain-onefeedapi/releases/latest) · [Dify plugin package](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/latest)

Install from the linked GitHub repositories. Start with a price lookup before authorizing any live request.


[WorkBuddy, 扣子, Dify and OpenClaw setup guide](https://github.com/onefeedapi/agent-integrations) · [DeepSeek Harness on npm](https://www.npmjs.com/package/@onefeedapi/dsh/v/0.1.0)

[如何查看小红书评论接口的参数、排序与价格](https://github.com/onefeedapi/agent-integrations#如何让智能体查小红书笔记评论如何控制费用) · Inspect the API before spending credits.

## Node.js 20+ · 无需密钥查看接口

```sh
npx -y onefeedapi describe xiaohongshu.notes.search
```

[CLI](https://www.npmjs.com/package/onefeedapi) · [JavaScript SDK](https://www.npmjs.com/package/@onefeedapi/sdk) · [MCP bridge](https://www.npmjs.com/package/@onefeedapi/mcp) · [Agent skills](https://github.com/onefeedapi/skills)

## Try a sample · 用示例数据试跑

| Goal | Start here |
|---|---|
| 小红书评论批量导出 · Export RedNote comments to CSV | [互动实验](https://onefeedapi.github.io/agent-integrations/comment-audit/) · [English walkthrough, n8n and Postman examples](https://onefeedapi.github.io/agent-integrations/comment-audit/#en) |
| Analyze comments, rank posts or review creator quotes · 评论分拣、笔记排行、达人报价 | [Five Dify and n8n workflows with sample JSON](https://github.com/onefeedapi/agent-integrations/tree/main/workflows) |
| Plan research in an AI assistant · 让智能体先列计划和费用 | [71 个可选技能 · All 71 workflows](https://github.com/onefeedapi/skills/blob/main/INSTALL.md) · [Skills.sh directory](https://skills.sh/onefeedapi/skills) |
| Check live API parameters · 查看实时接口参数 | [Dify plugin](https://marketplace.dify.ai/plugins/onefeedapi/onefeedapi) · [Apify preview](https://apify.com/onefeedapi/xiaohongshu-note-search) |

The workflow samples run offline. Live API calls use credits. Apify compute costs may apply even to a preview.

## Choose a workflow · 选择数据分析任务

Run these Python examples offline with synthetic data. Each repository supports one optional live page with an explicit USD budget.

- [Xiaohongshu API · 小红书收藏分析](https://github.com/onefeedapi/xiaohongshu-api)
- [Douyin API · 抖音视频互动分析](https://github.com/onefeedapi/douyin-api)
- [Douyin Index API · 抖音指数与关联词 CSV](https://github.com/onefeedapi/douyin-index-api)
- [TikTok API · 视频点赞率分析](https://github.com/onefeedapi/tiktok-api)
- [X (Twitter) API · 帖子搜索与每千次浏览回复数](https://github.com/onefeedapi/x-twitter-api)
- [WeChat Official Accounts API · 公众号文章目录](https://github.com/onefeedapi/wechat-api)
- [WeChat Channels API · 视频号作者分布](https://github.com/onefeedapi/wechat-channels-api)
- [Douyin Xingtu API · 星图达人筛选](https://github.com/onefeedapi/douyin-xingtu-api)
- [Xiaohongshu Pugongying API · 蒲公英报价对比](https://github.com/onefeedapi/pugongying-api)

- [YouTube API · 每千次播放评论数](https://github.com/onefeedapi/youtube-api)
- [Instagram API · 评论常见问题分类](https://github.com/onefeedapi/instagram-api)
- [Bilibili API · 每百次点赞收藏数](https://github.com/onefeedapi/bilibili-api)
- [Weibo API · 微博提及时间线（UTC）](https://github.com/onefeedapi/weibo-api)
- [Reddit API · 各社区评论数中位数](https://github.com/onefeedapi/reddit-api)
- [Zhihu API · 知乎问题去重](https://github.com/onefeedapi/zhihu-api)
- [Kuaishou API · 快手视频时长分布](https://github.com/onefeedapi/kuaishou-api)

## Export saved pages · 本地导出

Use saved JSON or the included samples to create CSV files offline. 无需密钥，可直接用示例数据试跑。

- [WeChat article index · 公众号文章目录去重](https://github.com/onefeedapi/wechat-article-export)
- [Xiaohongshu comments · 小红书评论去重与部分脱敏](https://github.com/onefeedapi/xiaohongshu-comment-export)
- [Keyword comparison · 对比小红书和抖音样本的关键词命中率](https://github.com/onefeedapi/onefeedapi/tree/main/examples/social-media-monitor)

## Start without a key

```sh
curl -fsS 'https://onefeedapi.com/v1/catalog' | python3 -c "import json,sys;print(len(json.load(sys.stdin)['data']['capabilities']))"
```

Clone this repository to preview a request locally. The preview sends nothing.

```sh
python3 examples/search.py douyin.xingtu.creators.search "特斯拉 测评 达人"
python3 examples/search.py xiaohongshu.notes.search "户外露营"
```

## 从一个问题开始

- 找测评达人：星图搜索用 content 匹配内容，查昵称用 nickname。先看样本规模，再比较互动。
- 做竞品监测：各平台分别取一页，保留原文链接，避免把不同平台的互动量直接相加。
- 查公众号文章：先确认公众号 ID，再读取文章列表。缺失的阅读量不能当作零。

## Developer projects

- [onefeedapi-python](https://github.com/onefeedapi/onefeedapi-python)
- [onefeedapi-js](https://github.com/onefeedapi/onefeedapi-js)
- [onefeedapi-cli](https://github.com/onefeedapi/onefeedapi-cli)
- [onefeedapi-mcp](https://github.com/onefeedapi/onefeedapi-mcp)
- [skills](https://github.com/onefeedapi/skills)

## Search recipes

| Operation | Documentation |
| --- | --- |
| `douyin.xingtu.creators.search` | [抖音星图达人搜索 · Douyin Xingtu creator search](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `xiaohongshu.pgy.creators.search` | [小红书蒲公英博主搜索 · Xiaohongshu PGY creator search](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `douyin.videos.search` | [抖音视频搜索 · Douyin video search](https://onefeedapi.com/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `xiaohongshu.notes.search` | [小红书笔记搜索 · Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `wechat_mp.accounts.search` | [微信公众号账号搜索 · WeChat Official Account name search](https://onefeedapi.com/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `wechat_channels.videos.search` | [微信搜一搜视频号视频搜索 · WeChat Channels video search](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `tiktok.videos.search` | [TikTok 视频搜索 · TikTok video search](https://onefeedapi.com/apis/tiktok/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `instagram.users.search` | [Instagram 用户搜索 · Instagram user search](https://onefeedapi.com/apis/instagram/users/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `x.posts.search` | [X 帖子搜索 · X post search](https://onefeedapi.com/apis/x/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `youtube.videos.search` | [YouTube 视频搜索 · YouTube video search](https://onefeedapi.com/apis/youtube/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `bilibili.videos.search` | [B站视频搜索 · Bilibili video search](https://onefeedapi.com/apis/bilibili/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `weibo.posts.search` | [微博实时搜索 · Weibo realtime search](https://onefeedapi.com/apis/weibo/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `kuaishou.videos.search` | [快手视频搜索 · Kuaishou video search](https://onefeedapi.com/apis/kuaishou/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `zhihu.posts.search` | [知乎内容搜索 · Zhihu content search](https://onefeedapi.com/apis/zhihu/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `reddit.posts.search` | [Reddit 帖子搜索 · Reddit post search](https://onefeedapi.com/apis/reddit/posts/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |
| `meta.ads.search` | [Meta 广告库搜索 · Meta Ad Library search](https://onefeedapi.com/apis/meta/ads/search/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) |

## Billing and privacy

Preview is free. For a live search install the OneFeedAPI Python client, configure ONEFEED_API_KEY in your local environment and explicitly pass --max-price with a USD limit. A new run is a new request. Each page can incur charges, including empty results and some failures. Check the receipt before retrying. Never put secrets or customer data in public issues.

[Docs](https://onefeedapi.com/docs/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [中文文档](https://onefeedapi.com/zh/docs/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi)

Contact: support@onefeedapi.com

**[从一条公开链接开始](https://onefeedapi.com/apis/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=field_note)**

已有笔记链接就直接查评论。只有关键词才需要先搜索、选定笔记，再读取评论。两步分开计费。

A known note URL skips a paid search. Search first only when the note is unknown.
