# JourniOne 正式 MCP

`POST https://journione.ai/api/mcp`，Streamable HTTP JSON-RPC 2.0，正式服务接受匿名调用。发送 `initialize`、`notifications/initialized`、`tools/list`。实时工具声明优先。

| 工具 | 输入与关键结果 |
| --- | --- |
| `create_travel_journal` | `trip_snapshot` 使用 `flipmind-trip-snapshot@1.0.0`，逐日提供具名地点。返回 `job_id`、`trip_id`、`preview_url` 和 `status` |
| `create_roadbook` | `text` 或已授权附件，加上 `privacy`。持链接可见，拒绝私人媒体。返回创建任务及预览 |
| `get_roadbook_status` | 提交同一次创建真实返回的 `job_id` 和 `preview_url`。读取 `status`、`is_complete`、`is_terminal`、`has_fallback` 和产物 |
| `search_hotels` | 提交日期 `checkIn`、`checkOut` 与地点锚点。查看 `hotels[].rooms` 的总价、夜价、币种和可订状态。默认每页 4 家，最多 8 家 |
| `search_flights` | 提交 `origin`、`destination` 和 `departure_date`。往返补充 `return_date`。从 `offers` 读取实际价格 |

业务响应在 `result.structuredContent`。HTTP 200 也可能带 `result.isError=true`，按实际业务错误处理。
