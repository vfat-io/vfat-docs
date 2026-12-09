---
label: MCP Server
order: 50
---

# MCP Server

[vfat.io/mcp](https://vfat.io/mcp) provides a public [Model Context Protocol](https://modelcontextprotocol.io) server so AI clients can query yield opportunities, inspect portfolios and PnL, fetch swap/bridge quotes, and prepare unsigned transactions directly.

### Connection Details

| Setting | Value |
| --- | --- |
| URL | `https://mcp.vfat.io/mcp` |
| Transport | Streamable HTTP (`POST`; `GET` and `DELETE` return `405`) |
| Authentication | None required (optional `x-api-key` header if you have a vfat API key) |
| Tool timeout | 60 seconds |
| Sessions | Stateless |

### Client Setup

#### Claude Code

```bash
claude mcp add --transport http --scope user vfat https://mcp.vfat.io/mcp
```

Run `/mcp` in Claude Code to verify the connection.

#### Codex

```bash
codex mcp add vfat --url https://mcp.vfat.io/mcp
```

Or add the server to `~/.codex/config.toml`:

```toml
[mcp_servers.vfat]
url = "https://mcp.vfat.io/mcp"
tool_timeout_sec = 60
```

#### Gemini CLI

```bash
gemini mcp add --transport http --scope user vfat https://mcp.vfat.io/mcp
```

Run `gemini mcp list` to verify the connection.

For other MCP clients, configure a remote server named `vfat` using Streamable HTTP, URL `https://mcp.vfat.io/mcp`, no authentication, and a 60-second tool timeout.

### Capabilities

- Yield discovery: list supported chains and protocols, look up token metadata and decimals, search yield opportunities by chain/protocol/APR/TVL, and read pool details and historical OHLC/volume/fee series.
- Portfolio and PnL: inspect wallet balances, farm/LP positions, lifetime PnL, and position history for any public address.
- Quotes and unsigned transactions: quote same-chain swaps, cross-chain bridges, deposits, withdrawals, moves, and rebalances, plus gas-cost and automation-threshold estimates.
- API assistance: search vfat API endpoints, request schemas, and code examples.

### Security Model

All quotes and transaction payloads returned by the MCP server are **unsigned**. The server holds no private keys, cannot sign transactions or move funds, and never accepts private keys or seed phrases. Always verify the chain, token addresses, decimals, raw base-unit amounts, target contract, calldata, value, slippage, and recipient in your wallet before signing.
