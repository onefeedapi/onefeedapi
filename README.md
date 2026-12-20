# OneFeedAPI

<img src="https://raw.githubusercontent.com/onefeedapi/onefeedapi/main/logo.svg" alt="OneFeedAPI" width="64" height="64">

**Social data for developers and AI agents · 社交平台数据 API 与 MCP**

Research creators, compare brand mentions and explore public posts across Douyin, Xiaohongshu, WeChat, TikTok, X and more. Use the same API for scripts and AI workflows.

[Explore the API](https://onefeedapi.com/apis/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [中文首页](https://onefeedapi.com/zh/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [Connect MCP](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi)

[Python SDK on PyPI](https://pypi.org/project/onefeedapi/) · [Glama MCP connector](https://glama.ai/mcp/connectors/io.github.onefeedapi/onefeedapi-mcp)

```sh
python -m pip install onefeedapi
```

## 按任务开始 · Choose a workflow

| 任务 | 免费起步 · Start without a key | 工具 |
|---|---|---|
| 视频号转文字 · WeChat Channels | [预览 SRT 与逐字稿](https://onefeedapi.com/zh/tools/wechat-channels-transcript/?utm_source=github&utm_medium=referral&utm_campaign=wechat-channels-mcp) | [MCP](https://github.com/onefeedapi/wechat-channels-mcp) · [CLI](https://github.com/onefeedapi/wechat-channels-api) |
| 小红书笔记与评论 · RedNote | [检查接口和价格](guides/rednote-mcp.md) | [MCP](https://github.com/onefeedapi/xiaohongshu-mcp) · [CSV / JSON](https://github.com/onefeedapi/xiaohongshu-comment-export) |
| 公众号文章目录 · WeChat Official Accounts | [试跑离线样例](guides/wechat.md) | [CSV / Markdown](https://github.com/onefeedapi/wechat-article-export) |

Start with an offline demo or a free schema lookup. Live data requires an API key and a spending limit. 空结果和部分异常可能产生费用，查询前请核对价格。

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
| 小红书评论翻页去重 · Check overlapping comment pages | [互动实验](https://onefeedapi.github.io/agent-integrations/comment-audit/) · [English walkthrough, n8n and Postman examples](https://onefeedapi.github.io/agent-integrations/comment-audit/#en) |
| Analyze comments, rank posts or review creator quotes · 评论分拣、笔记排行、达人报价 | [Five Dify and n8n workflows with sample JSON](https://github.com/onefeedapi/agent-integrations/tree/main/workflows) |
| Plan research in an AI assistant · 让智能体先列计划和费用 | [24 skills on Skills.sh](https://skills.sh/onefeedapi/skills) |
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

[Docs](https://onefeedapi.com/docs/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [中文文档](https://onefeedapi.com/zh/docs/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi) · [Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi)

Contact: support@onefeedapi.com

**[从一条公开链接开始](https://onefeedapi.com/apis/?utm_source=github&utm_medium=referral&utm_campaign=onefeedapi&utm_content=field_note)**

已有笔记链接就直接查评论。只有关键词才需要先搜索、选定笔记，再读取评论。两步分开计费。

A known note URL skips a paid search. Search first only when the note is unknown.
