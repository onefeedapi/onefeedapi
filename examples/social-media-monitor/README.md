# Cross-platform keyword monitor

跨平台关键词监测。按小红书、抖音的顺序输入两份搜索响应，分别统计去重后的样本数、标题或正文包含关键词的数量和命中比例。比较的是当前样本，不能用作平台市场份额。 Compare keyword matches in two saved search pages. Supply Xiaohongshu first, then Douyin.

## Offline demo · 离线运行

Python 3.9+ with the standard library. Uses synthetic records by default. No API key or network access.

```sh
python3 -m unittest
python3 report.py --out demo.csv
```

## Saved responses · 使用已有响应

Save each successful API JSON response as a separate UTF-8 file containing data.items. Keep private data outside version control. Existing output files are never overwritten.

```sh
python3 report.py private/rednote.json private/douyin.json --keyword coffee --out result.csv
```

[OneFeedAPI Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=social-media-monitor) · [xiaohongshu.notes.search](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=social-media-monitor) · [douyin.videos.search](https://onefeedapi.com/zh/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=social-media-monitor)

脚本不发起请求。获取新数据可能按页计费，请先核对[价格](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=social-media-monitor)。
