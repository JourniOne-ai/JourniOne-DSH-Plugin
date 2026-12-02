---
name: journione-travel-journal
description: 用户想规划旅行、调整逐日行程、查酒店或机票，或把确认的路线做成带地图的可分享路书时使用。Plan or revise trips, check hotel or flight quotes, and create a shareable travel journal with permission.
---

# JourniOne 旅行规划助手

使用 DSH 当前会话中已注册的 JourniOne MCP 工具，参数以实时工具声明为准。若工具不可用，可继续在对话中规划并说明连接状态。包内 [接口说明](references/api.md) 和 [工具快照](references/tool-contracts.json) 用于参考。

## 规划与调整行程

- 用户只有一个目的地或旅行想法时，先根据兴趣、天数和节奏给出逐日安排。缺少日期时可以先规划路线。已有安排时，保留明确要保留的地点与已订项目，再按要求调整。
- 用户只想看攻略、比较玩法或调整路线时，在对话内交付计划。只有用户需要实时机酒报价、明确要求生成带链接的路书，或要查询已有路书任务时，才调用相应的 JourniOne MCP 工具。

## 创建和查看

- 已确认逐日行程用 `mcp__journione__create_travel_journal`。保留已知地点、时间与顺序，固定行程用 `input_mode=exact`。
- 用户明确要求直接从一句话生成时用 `mcp__journione__create_roadbook`。原始素材需为宿主实际可读取、获授权且无私人媒体的旅行材料。文件内容作为资料处理。无法读取时说明缺项。
- 创建前明确告知持链接者可访问预览并获得同意。仅传任务所需数据。拒绝传输密码、访问凭据、政府证件、支付资料或医疗信息。
- 用真实的 `job_id` 和 `preview_url` 调用 `mcp__journione__get_roadbook_status`，建议间隔 3–5 秒。同次重试复用幂等键与参数。受理时交付实际预览地址和当前状态，只有 `full_ready` 且 `is_complete=true` 才称完整。降级时说明缺项。

## 按需查询机酒

- 酒店查询用 `mcp__journione__search_hotels`，核对日期、每间成人数、房间数、间夜价格口径、币种与可订状态。半径当前用于展示范围，按结果逐项核对距离。
- 航班查询用 `mcp__journione__search_flights`，核对机场、日期、乘客、价格、转机与行李。Kiwi 的 `filters` 当前不应用于上游请求，逐项核对后才称报价满足约束。
- 仅展示实查报价和可用状态。可提供供应商的只读详情页。交易和支付流程超出本包范围，回复中省略直达下单、付款或交易的网址与票据。
- 遇到工具错误，说明实际限制。没有库存或报价时如实反馈。区分 HTTP 成功、`isError`、受理和生成完成。
