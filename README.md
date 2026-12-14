# Crypto Market Data API（加密行情 API）

[English](#english) · [中文](#中文)

## English

This repo reads public Crypto Market Data data with Python or curl. You can read token prices and price history, the market-cap ranking, and token unlock schedules. You need one EveryInfra API key. You do not need to sign in or send a cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 to $9.60 per 1,000 calls. Failed calls and empty results are not charged. The EveryInfra Crypto Market Data API has 5 capabilities, all listed on the platform page: <https://everyinfra.com/en/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/crypto-market-api.git
cd crypto-market-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py ranking --out ranking.csv
python main.py price coingecko:bitcoin --out price.csv
python main.py chart coingecko:ethereum --out chart.csv
python main.py unlocks ARB --out unlocks.csv
```

- For `price` and `chart`, write the token as `coingecko:<coin id>` (for example coingecko:bitcoin) or `chain:contract address` (for example ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7).
- `chart` returns the latest 30 daily price points by default; `--period` switches to 5m, 15m, 1h, 4h, 12h or 1w.
- For `unlocks`, pass a token symbol such as ARB, OP or APT; it returns the current month's unlock records by default.
- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"crypto_market","action":"token_ranking","params":{}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `token_price`, `token_chart`, and `tokenomics` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `token_ranking` | $9.60 |
| `token_price` | $1.39 |
| `token_chart` | $1.39 |
| `tokenomics` | $9.60 |

- Billing is per call, about $0.0014 to $0.0096 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- `token_ranking` is billed by the rows you ask for: every 20 rows count as one call, and blocks that come back with no rows are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_pricing>
- Prices for the 1 other Crypto Market Data capability are on the platform page: <https://everyinfra.com/en/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `token_ranking` (token ranking)

| Field | Meaning |
|---|---|
| `rank` | Position in this ranking, from 1 (token_ranking). |
| `symbol` | Token symbol, such as BTC or USDT. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `price_usd` | Price in US dollars. |
| `change_24h_pct` | 24-hour price change in percent (0.76 means +0.76%). |
| `market_cap_usd` | Circulating market cap in US dollars. |
| `volume_24h_usd` | 24-hour trading volume in US dollars. |
| `ath_usd` | All-time high price in US dollars. |
| `ath_at` | Time of the all-time high, ISO 8601 UTC. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/crypto-market-api/token_ranking?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_fields_token_ranking>

#### `token_price` (token prices)

| Field | Meaning |
|---|---|
| `token` | The token as written in the request (chain:contract-address or coingecko:id). |
| `symbol` | Token symbol, such as BTC or USDT. |
| `price_usd` | Price in US dollars. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/crypto-market-api/token_price?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_fields_token_price>

#### `token_chart` (token price history)

| Field | Meaning |
|---|---|
| `token` | The token as written in the request (chain:contract-address or coingecko:id). |
| `symbol` | Token symbol, such as BTC or USDT. |
| `price_usd` | Price in US dollars. |
| `price_at` | Time of this price, ISO 8601 UTC. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/crypto-market-api/token_chart?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_fields_token_chart>

#### `tokenomics` (token unlock schedule)

| Field | Meaning |
|---|---|
| `symbol` | Token symbol, such as BTC or USDT. |
| `date` | The day of this point (tokenomics), ISO 8601 UTC midnight. |
| `circulating_supply` | Circulating supply. |
| `total_supply` | Total supply. |
| `max_supply` | Maximum supply; absent for tokens without a cap. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |

All parameters and fields: <https://everyinfra.com/en/crypto-market-api/tokenomics?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_fields_tokenomics>

### FAQ

**Do I need to sign in or send a cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_faq>

**Can I connect the Crypto Market Data API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_faq>.

**What legal points apply when I use Crypto Market Data data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which Crypto Market Data data can I get?**

The EveryInfra Crypto Market Data API has 5 capabilities:

- token prices
- token price history
- token ranking
- token unlock schedule
- token generation event status

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py ranking --out ranking.csv` | 2026-12-06 01:22 | 20 | $0.009597 |
| `python main.py price coingecko:bitcoin --out price.csv` | 2026-12-06 01:23 | 1 | $0.001389 |
| `python main.py chart coingecko:ethereum --out chart.csv` | 2026-12-06 01:23 | 30 | $0.001389 |
| `python main.py unlocks ARB --out unlocks.csv` | 2026-12-06 01:23 | 1 | $0.009597 |

## 中文

本仓库用 Python 或 curl 读加密行情公开数据：读代币价格和历史价格、市值排行和代币解锁时间表。只需一把 EveryInfra API Key，不用登录和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39 到 $9.60，失败和空结果不收费。加密行情共 5 个能力：<https://everyinfra.com/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/crypto-market-api.git
cd crypto-market-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py ranking --out ranking.csv
python main.py price coingecko:bitcoin --out price.csv
python main.py chart coingecko:ethereum --out chart.csv
python main.py unlocks ARB --out unlocks.csv
```

- `price` 和 `chart` 的代币写成 `coingecko:<币的 id>`（如 coingecko:bitcoin），或 `链:合约地址`（如 ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7）。
- `chart` 默认给最近 30 个日线价格点，`--period` 可换成 5m、15m、1h、4h、12h、1w。
- `unlocks` 传代币符号（如 ARB、OP、APT），默认给当月的解锁记录。
- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"crypto_market","action":"token_ranking","params":{}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`token_price`、`token_chart`、`tokenomics` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 代币排行 | `token_ranking` | $9.60 |
| 代币价格 | `token_price` | $1.39 |
| 代币历史价格 | `token_chart` | $1.39 |
| 代币解锁时间表 | `tokenomics` | $9.60 |

- 按调用次数计费，每次约 $0.0014 到 $0.0096；失败、空结果、参数错误和鉴权失败都不收费。
- `token_ranking` 按要的条数计费，每 20 条算一次调用，没返回数据的部分不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_pricing>
- 加密行情其他 1 个能力的单价见平台页 <https://everyinfra.com/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `token_ranking`（代币排行）

| 字段 | 含义 |
|---|---|
| `rank` | 在这次排行里的名次，从 1 开始（token_ranking）。 |
| `symbol` | 代币符号（如 BTC、USDT）。 |
| `name` | 名称。 |
| `price_usd` | 价格，美元。 |
| `change_24h_pct` | 24 小时涨跌幅，百分比（0.76 即 +0.76%）。 |
| `market_cap_usd` | 流通市值，美元。 |
| `volume_24h_usd` | 24 小时成交额，美元。 |
| `ath_usd` | 历史最高价，美元。 |
| `ath_at` | 历史最高价时间，ISO 8601 UTC。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/crypto-market-api/token_ranking?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_fields_token_ranking>

#### `token_price`（代币价格）

| 字段 | 含义 |
|---|---|
| `token` | 请求里的代币写法（链:合约地址 或 coingecko:id），和请求一致。 |
| `symbol` | 代币符号（如 BTC、USDT）。 |
| `price_usd` | 价格，美元。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/crypto-market-api/token_price?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_fields_token_price>

#### `token_chart`（代币历史价格）

| 字段 | 含义 |
|---|---|
| `token` | 请求里的代币写法（链:合约地址 或 coingecko:id），和请求一致。 |
| `symbol` | 代币符号（如 BTC、USDT）。 |
| `price_usd` | 价格，美元。 |
| `price_at` | 这个价格的时间，ISO 8601 UTC。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/crypto-market-api/token_chart?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_fields_token_chart>

#### `tokenomics`（代币解锁时间表）

| 字段 | 含义 |
|---|---|
| `symbol` | 代币符号（如 BTC、USDT）。 |
| `date` | 这一天（tokenomics，ISO 8601 UTC 当天零点）。 |
| `circulating_supply` | 流通量。 |
| `total_supply` | 总供应量。 |
| `max_supply` | 最大供应量；没有上限的代币没有这个字段。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |

完整参数和字段：<https://everyinfra.com/crypto-market-api/tokenomics?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_fields_tokenomics>

### 常见问题

**调用时要不要登录或提供 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_faq>

**能把加密行情接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_faq>。

**用加密行情数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到加密行情的哪些数据？**

加密行情有 5 个能力：代币价格、代币历史价格、代币排行、代币解锁时间表、代币生成事件状态。每个能力的参数和返回字段见平台页 <https://everyinfra.com/crypto-market-api?utm_source=github&utm_medium=example_repo&utm_campaign=crypto-market-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py ranking --out ranking.csv` | 2026-12-06 01:22 | 20 | $0.009597 |
| `python main.py price coingecko:bitcoin --out price.csv` | 2026-12-06 01:23 | 1 | $0.001389 |
| `python main.py chart coingecko:ethereum --out chart.csv` | 2026-12-06 01:23 | 30 | $0.001389 |
| `python main.py unlocks ARB --out unlocks.csv` | 2026-12-06 01:23 | 1 | $0.009597 |

`token_ranking` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT
