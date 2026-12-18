# 视频号转文字与公众号文章目录怎么导出
## WeChat Channels transcripts and Official Account indexes

OneFeedAPI 团队编写。这里用随仓库提供的样例演示文件格式，不把模拟测试当成线上成功率。视频能听到的口播和公众号文章目录是两类数据，分别走两个工具。

| 想得到什么 | 输入 | 输出 |
|---|---|---|
| 给视频口播加字幕 | 视频号分享链接或 export_id | TXT、SRT |
| 对照公众号一段时间的发文主题 | 公众号 ID，或先按名称搜索 | CSV、Markdown 目录 |

### 先看双语字幕工具的输出

[在浏览器展开免费样例](https://onefeedapi.com/zh/tools/wechat-channels-transcript/?utm_source=github&utm_medium=referral&utm_campaign=wechat-transcript)。本地也能试，以下命令不需要密钥。

```sh
git clone https://github.com/onefeedapi/wechat-channels-api.git
cd wechat-channels-api
python3 transcript.py --demo --out offline
cat offline/video.srt
```

第一句从 0 到 2.5 秒，第二句从 2.5 到 6 秒。用字幕编辑器打开 video.srt，可以直接检查这两个时间段。

真实查询需安装 Python SDK 并在本地安全配置 ONEFEED_API_KEY。以下命令只做预算预演。单次基础费用 $0.16，每分钟另计 $0.0038，单次封顶 $0.179。$0.10 体验金不足以做一次真实转写。请查看当前定价和回执。

```sh
python3 transcript.py --dry-run --url https://weixin.qq.com/sph/EXAMPLE --max-price 0.179 --max-budget 0.179 --max-polls 10
```

换成自己的公开分享链接，确认费用后才把 --dry-run 改为 --live。若收到 processing，工具按建议间隔使用 job 查询进度。网络超时后先查账单，避免重复提交原链接。

### 同名公众号如何选择

用[公众号导出工具](https://github.com/onefeedapi/wechat-article-export)的 --query 搜索名称，核对候选账号和编号。搜索单独计费，已知 ID 时直接使用 --id。以下命令只做预演。

```sh
python3 export.py --dry-run --id ACCOUNT_ID --max-price 0.02 --max-budget 0.10 --max-pages 5
```

最多预留五页的费用。标题、发布时间和链接会写入目录，文章正文不会被下载。结果不足一页或游标重复时，不要靠重复请求凑满行数。

### English quick guide

Run the demo above to inspect the two caption intervals without credentials. For a real video use a public share URL. The CLI writes UTF-8 text and SubRip subtitles. If the API returns a processing job, the tool polls it within your limit. A timeout can leave billing uncertain. Check receipts before starting again.

For an Official Account archive, use the separate article exporter. An account ID avoids a paid account search. The Markdown file is an index of titles, timestamps and links. Review the [current rates](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=wechat-transcript) before switching to live mode.
