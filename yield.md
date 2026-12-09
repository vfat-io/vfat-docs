---
label: Yield
order: 100
---

# Yield

[vfat.io/yield](https://vfat.io/yield) lists liquidity pools and farms across supported EVM chains and DeFi protocols. See [vfat.io/protocols](https://vfat.io/protocols) for the current list of supported protocols and chains.

![Yield View](img/yield/yield-view.png)

Each row represents a pool and shows its TVL, 7-day volume, earnings, and APR. Pools can support two deposit modes: **Unstaked** (providing liquidity to the pool for swap fees) and **Staked** (depositing and staking into a farm for token incentives, plus swap fees where the protocol retains them for staked LPs). Use the filters above the table to view **Staked** farms, **Unstaked** pools, or both, or narrow by chain, protocol, fee tier, and APR.

Supported pool types include volatile and stable AMM pairs (vAMM/sAMM, Uniswap V2, Curve), concentrated liquidity (Uniswap V3/V4, Aerodrome/Velodrome Slipstream, Algebra), Liquidity Book (discrete price bins), and Ekubo.

### Depositing

On wider screens, the **Deposit** button at the end of a supported row quick-deposits the chain's native token with no automation (using the pool's average range on concentrated-liquidity pools, or fixed `±10` bins on Liquidity Book; disabled on pools without quick-deposit support or an average range):

![Quick Deposit](img/yield/quick-deposit.png)

Click any pool row to open the full action pane:

![Action Menu](img/yield/action-menu.png)

From the action pane you can deposit any token in your wallet, provide both underlying tokens without a swap, or fund a supported deposit from another chain. For concentrated-liquidity pools you also set your price range and can enable [Automation](automation/index.md) alongside the deposit. Expand the deposit details to inspect slippage, price impact, max dust, and the swap route before signing:

![Route View](img/yield/route-view.png)

### Managing Positions

Open positions appear in [Portfolio](portfolio.md) (legacy `/deposits` and `/positions` links redirect there), where you can track range status, unclaimed rewards, and PnL across chains and wallets:

![Position View](img/yield/position-view.png)

Row quick actions let you compound or harvest in one click, and open a quick review panel to rebalance out-of-range positions or exit (which can also run immediately once you tick **Skip this review next time**). Selecting a position opens tabs to increase, withdraw (to a single token, underlying tokens, or the LP/NFT), rebalance, harvest (keeping reward tokens or converting them to a chosen token), compound, or move the position to another pool:

![Harvest](img/yield/harvest.png)

### Contract Infrastructure

Yield positions are held in [Sickle](sickle.md) (shown as your **vfat account** in the app), a self-custodied contract deployed per chain on your first deposit. Sickle batches swaps, liquidity adds, and staking into a single transaction through registered strategy contracts.

Contracts have been audited multiple times; see [Audits](audits.md) for published reports. Smart contracts carry risk regardless of audits, as do the underlying pools you enter.
