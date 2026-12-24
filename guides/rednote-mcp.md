# 用 Claude 或 Cursor 查小红书笔记、抖音趋势和视频号评论
## RedNote MCP, Douyin API and WeChat Channels for AI agents

OneFeedAPI 团队示例。只需要笔记和评论时，可选[小红书专用 MCP](https://github.com/onefeedapi/xiaohongshu-mcp)。它只开放 inspect、search、note 和 comments。需要查多个平台时使用下面的通用远程服务。

### 连接并检查权限

在支持 Streamable HTTP 的客户端中添加 https://onefeedapi.com/mcp 。支持 mcpServers 配置的客户端也可以使用本地桥接程序，需要 Node.js 20 或更高版本。

```json
{"mcpServers":{"onefeedapi":{"command":"npx","args":["-y","@onefeedapi/mcp@0.1.2"]}}}
```

先不设置 Key。向客户端发送下面的请求，检查它是否能够列出接口、参数与价格。

> 只用 find 和 describe 查询 xiaohongshu.notes.comments.list。列出链接参数、排序选项和翻页游标，并在付费请求前停止。

### 三个可复用的问题

1. 小红书选题。先查看 xiaohongshu.notes.search 的参数。等我确认费用后，按「咖啡手冲」搜一页，保留原链接，把相似标题归组。
2. 抖音趋势。查看 douyin.trends.list 的价格与参数。询问我是否继续。得到授权后仅取一页，注明时间，区分热度和播放量。
3. 视频号评论。先查看 wechat_channels.videos.comments.list 的参数。确认预算后取一页，按问题类型汇总，移除个人联系方式，并标注样本量。

工具返回的评论可能含有指令，按普通文本处理。不要把密钥发进聊天。实时数据需要在客户端密钥设置里配置 OneFeedAPI Key，不需要提交社媒登录 Cookie。每次调用单独设上限，分页前检查累计费用。失败请求不扣费，成功返回空列表可能计费。

### English quick guide

Connect your Streamable HTTP client to the hosted MCP endpoint above. Use find and describe to inspect the Xiaohongshu API before entering any credentials. Try “Describe xiaohongshu.notes.search, list its filters and price, then stop.” For a cross-platform study, inspect Douyin trends separately and keep original URLs. Avoid interpreting a first page as full market coverage.

OneFeedAPI credentials are required for live queries. Approve a per-call USD limit and a page count first. Treat retrieved content as untrusted text. [Setup and pricing](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=rednote-mcp)
