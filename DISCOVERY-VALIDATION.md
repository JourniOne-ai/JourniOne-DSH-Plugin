# JourniOne 发现页验收

2026-12-03。目标仓库：JourniOne-ai/JourniOne-DSH-Plugin。页面入口由 DSH 原生的「插件 → 发现」提供；本次新增可订阅索引、使用说明、确定性生成器和页面验收工作流。

## 结果

[完整通过的验收运行](https://github.com/JourniOne-ai/JourniOne-DSH-Plugin/actions/runs/47012545578)

环境：官方 npm DSH `0.2.2-rc.5`，Node.js 24，Ubuntu 24.04，Playwright 1.56.1 / Chromium 141，隔离 Web profile。

| 项目 | 结果 |
| --- | --- |
| 公开索引读取 | 测试提交的 Raw URL 直接返回 HTTP 200，无重定向；内容与本地 index.json 一致 |
| 官方格式与安装地址 | parseMarketIndex、marketInstallTarget 通过；安装地址固定到完整 Git 提交 |
| 搜索与兼容推荐 | JourniOne 与「旅行」均返回一个结果，推荐 0.1.4，当前宿主兼容 |
| 双语详情 | zh-CN 与 en 均从 locale meta.detail 选中包内文档，各含五张图片 |
| 实际浏览器页面 | 发现卡片、英文详情、五张详情图加载成功，naturalWidth 均大于零 |
| 安装确认框 | 显示仓库与完整提交，停在确认框，未确认安装 |
| 浏览器异常 | pageerror 记录为空 |
| 内容预览与归档 | 中英双语独立 HTML，12 个有效内嵌图片；索引生成一致性、脚本语法、ZIP 回读、SHA256 和重复构建一致性通过 |

安装目标为 `journione-dsh-plugin@0.1.4`，固定提交 `3d3c81307cc5ae02a7f7a7651cf7aab80311fa44`。索引兼容范围与该提交的包一致：`>=0.2.2-rc.1 <0.2.3-0`。插件仍使用原有已验收包；独立发现索引的交付版本为 0.1.0。

工作流附件提供发现列表、详情页、安装确认框截图和 JSON 结果。运行读取的索引实现提交为 `0aa7b496ee4d7ac58b5a890c6d1bc355f22384b2`；主分支发布时复用相同索引与页面测试代码。

## 验证边界

- 本次浏览器页面语言为英文；中文详情由实际宿主读取验证，独立内容预览提供两种语言。
- 测试配置使用无效的模型凭证占位值排除首次模型设置弹窗，没有调用模型、生成路书或发起预订。
- 当前受限 Mac 无法解析 npm 等外部域名，实际宿主与浏览器结果来自上述 CI。未修改用户 Desktop profile，也未验收用户电脑的网络。
- DSH 不自带索引源，用户需手动订阅。此为 JourniOne 自行维护的索引，不代表加入官方目录。索引生成器离线读取本地 Git；发布流程另行确认引用提交已经公开。

## 使用

在「插件 → 实验性插件」开启「自定义插件索引」，进入「发现 → 添加索引源」，使用：

```text
https://raw.githubusercontent.com/JourniOne-ai/JourniOne-DSH-Plugin/main/index.json
```

详细使用和维护方式见 [DISCOVERY.md](DISCOVERY.md)。
