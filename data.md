---
label: Data
order: 60
---

# Data Views

The **Data** menu in the vfat.io navigation provides four public market-overview pages alongside [Status](support.md).

### Protocols (`/protocols`)

[vfat.io/protocols](https://vfat.io/protocols) lists every DeFi protocol integrated with vfat.io, updated as new integrations ship. Top KPIs summarize total protocol count, aggregate protocol TVL, total TVL held in Sickle accounts (**vfat TVL**), vfat's share of TVL, farm and pool counts, open positions, and average position size.

The table breaks these figures down per protocol along with supported chains, user counts, and average APR. Search by protocol name, filter by chain, or click any row to open [Yield](yield.md) filtered to that protocol.

### Tokens (`/tokens`)

[vfat.io/tokens](https://vfat.io/tokens) is a searchable directory of tokens indexed across supported chains, sorted by on-chain liquidity by default. Search by symbol (partial, case-insensitive) or exact contract address, and filter by chain. Each row shows current price, 24h change, and a 24h chart. Clicking a token opens its liquidity page (`/token?chainId=<id>&tokenAddress=<address>`).

Tokens outside vfat's whitelist or with detected transfer issues display a warning shield:

| Shield | Meaning |
| --- | --- |
| Unverified token (amber) | Outside vfat's whitelist with no completed backend assessment |
| Transfer tax observed (amber) | Sampled transfers delivered less than the amount sent |
| Transfers may fail (red) | Transfer or sellability restriction detected |

### Lending Markets (`/lending-markets`)

[vfat.io/lending-markets](https://vfat.io/lending-markets) is a **read-only** market discovery table comparing lending markets across chains and protocols. It displays total market count, liquidity, borrowed amounts, and utilization, with server-side search, chain filtering, and sorting (50 markets loaded per page). Supply and borrow APY rates are not currently shown.

This page does not execute lends or borrows — use it to compare liquidity and borrow demand, then interact directly on the underlying protocol. Existing lending positions held by your wallet appear in [Portfolio](portfolio.md), where supported repay, withdraw, and exit actions are available.

### Stats (`/stats`)

[vfat.io/stats](https://vfat.io/stats) displays platform-wide totals (TVL, chains covered, farms, pools, users, open positions, and average position size) above a per-chain breakdown table. Selecting a chain row (or opening `/stats?chainId=<id>`) shows individual positions on that chain, searchable by token symbol or pair label and filterable by protocol.

If some chain data fails to refresh, Stats retains available totals and displays a completeness notice until a full refresh succeeds.
