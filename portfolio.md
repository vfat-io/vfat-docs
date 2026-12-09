---
label: Portfolio
order: 95
---

# Portfolio View

[vfat.io/portfolio](https://vfat.io/portfolio) displays all liquidity positions, farms, vaults, lending accounts, locks, and wallet tokens across supported EVM chains. Legacy `/deposits` and `/positions` links redirect here.

![Main view](img/portfolio/main-view.png)

After connecting a wallet or entering a `0x` address or ENS name, Portfolio lists every holding with its balance, current price, USD total, and status. Concentrated-liquidity rows include a range bar showing whether the pool price is inside or outside your range, and the **Portfolio** header count displays a red indicator when any position is out of range.

You can search by token symbol, pair (`ETH/USDC`), tick spacing (`CL100`), exclusion (`-wstETH`), or contract address:

![Token search](img/portfolio/search-bar.png)

Filter by chain, protocol, position type (Farms, Pools, Vaults, Locks, Lending, Tokens), status (Active, Out of range, Inactive), value (defaults to `>= $1.50`), APR, or automation state. Group rows by chain, protocol, or status to run [Moves & Batch Actions](moves-and-batch.md):

![Filter options](img/portfolio/token-filter.png)

### Multiple Wallets

Add additional connected or watched addresses in the wallet center:

![Add addresses](img/portfolio/add-address.png)

When viewing multiple wallets, expand any asset row to see which wallet holds which balance:

![Sub-balances](img/portfolio/sub-balances.png)

Actions on another wallet's row quote for that wallet automatically; before signing, the transaction dialog switches or connects the owning wallet.

### Position Analytics and History

Selecting any Sickle position opens its action pane alongside performance analytics and full transaction **History**:

| Section | What it shows |
| --- | --- |
| **Total PnL**, **ROI**, **APR** | Lifetime performance across rebalances, including harvested fees and rewards (reopening after a full exit starts a new PnL period while History keeps prior transactions) |
| **Where your PnL came from** | Splits Total PnL into hold return, LP fees (paid, compounded, unclaimed), rewards, impermanent loss (realized and current), and vfat fees, alongside wallet gas paid |
| **In range, 30d** | Daily pips over the last 30 UTC days showing whether pool price reached a concentrated position's range |
| **Rebalances (24h)** and **Cost breakdown** | Completed rebalance count, average interval, vfat fees, automation gas, and wallet gas |

Unstaked V3/V4 range NFTs held directly in your wallet also display PnL, fees earned, net deposits, and time in range since mint or transfer where measurable.

### Token Liquidity

Clicking the link next to a token price opens its liquidity page, for example [Mainnet USDC](https://vfat.io/token?chainId=1&tokenAddress=0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48):

![Token liquidity](img/portfolio/token-liquidity.png)
