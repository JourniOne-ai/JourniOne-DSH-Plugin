<p align="center"><a href="https://journione.ai/"><img src="docs/assets/journione-lockup.svg" alt="JourniOne" width="360"></a></p>

# JourniOne · DeepSeek Harness 旅行规划插件

[English](README.md) · [简体中文](README.zh-CN.md)

**把想去的地方，变成一趟真正能出发的旅行。**

从一句旅行想法开始，JourniOne 帮你排好每天怎么玩，找到适合路线与预算的酒店，再把整趟旅程做成和 Flipbook 一样精美、可探索、可分享的 **Travel Journal 可交互旅行手册**。少花时间做攻略，多一点对目的地的了解，让旅行更省心，也让预算花得更值。

![JourniOne 可视化路书封面：东京、北京、黄金海岸、马尔代夫等旅行主题](docs/assets/readme/journione-travel-journal-covers.webp)

## 从旅行想法，到能照着走的计划

告诉 JourniOne 你想去哪里、喜欢什么、和谁出发，或把已有行程、照片与资料交给它。它会围绕你的兴趣与节奏安排逐日路线，核实关键地点与交通，兼顾游玩、吃饭、移动和休息，让计划更贴近真实出行。

![JourniOne 规划能力展示：来源信息、机酒查询与可探索的旅行内容](docs/assets/readme/journione-planning-features.webp)

确认后，行程会成为一份像翻阅旅行手册一样、可以继续探索细节的可视化路书：在 **Journal 视图**看图文与每日安排，在 **Map 视图**看地点和路线，点开感兴趣的地点了解更多信息。出发前用它认识目的地，旅途中用它查看接下来的安排。

![川西行程的 Map 视图：地图点位与逐日安排并列查看](docs/assets/readme/journione-map-itinerary.webp)

*在地图上查看地点分布，并对照每天的行程与交通安排。*

还没定日期、没订机票酒店，也可以先排好路线。你可以随时调整，决定生成时再说：“按这版生成旅行日志。”

## 按路线查询酒店与航班

需要时查询酒店与航班报价，结合逐日路线核对价格、房型、取消条件、可订状态、抵离时间与机场接驳，再把结果接回同一份行程。

![川西路书的酒店、航班与费用展示](docs/assets/readme/journione-hotel-flight-bookings.webp)

## 把旅行想法分享出去

把精美的路书、行程卡片或分享链接发给朋友，也可以发布到社交媒体。别人既能欣赏你的旅行想法，也能了解每天怎么玩、地点在哪里，让一份计划成为同行讨论的起点，或启发下一趟旅行。

![川西可视化路书与目的地概览：图文呈现每天的体验和旅行亮点](docs/assets/readme/journione-journal-overview.webp)

*一份可探索的图文路书，让朋友看懂你的旅行想法与路线亮点。*

行程链接可免登录查看；登录后可以保存为自己的日志，继续调整，再通过页面分享。Google Maps 逐日路线方便查看当天的地点与顺序。图片和地图效果请以页面实际状态为准。

分享前去掉不希望公开的个人资料、照片与文档内容。获得公开链接的人也可能访问其中的信息，详见 [隐私与分享](https://github.com/JourniOne-ai/JourniOne-Planning-Skills/blob/main/PRIVACY.md)。

## 安装

需要 Node.js 24.9+ 和 DeepSeek Harness 0.2.2 系列（从 0.2.2-rc.1 起，推荐 0.2.2-rc.5）。

```sh
dsh plugin --profile web add github:JourniOne-ai/JourniOne-DSH-Plugin
dsh --profile web
```

在 DSH 中配置模型后，直接描述旅行需求，也可输入 `/journione-travel-journal`。插件连接 `https://journione.ai/api/mcp`，JourniOne 路书创建和状态查询使用公开接口。

[安装与验证](INSTALL.md) · [原 JourniOne Skill](https://github.com/JourniOne-ai/JourniOne-Planning-Skills)

## 兼容性与验证

插件版本 0.1.4，兼容范围为 `>=0.2.2-rc.1 <0.2.3-0`。DSH rc.2 和 rc.5 均已在 Windows、macOS、Linux 的实际宿主通过 GitHub/tgz 安装、Skill 加载、五个 MCP 工具发现、路书创建与状态查询。rc.5 路书达到 `full_ready`，地图产物就绪。以上通过宿主代码调用验证，自然语言对话与用户 Desktop 界面仍需单独验收；其余获准安装的版本未逐一实测。详见 [兼容性与测试证据](docs/COMPATIBILITY.md)。

## 素材来源

产品介绍、Logo 和截图复用并适配自 [JourniOne Planning Skills 仓库](https://github.com/JourniOne-ai/JourniOne-Planning-Skills)。[MIT](LICENSE) © 2026 JourniOne。
