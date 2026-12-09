---
label: Fees
order: 30
---

# Fee Structure

Standard vfat strategy fees are listed below. Network gas, underlying DEX swap fees, bridge protocol/messaging fees, and token transfer taxes are separate.

### Deposits, Withdrawals, Bridges, and Moves

A swap during deposit or withdrawal carries a fee even if you start from one of the pool's underlying tokens:

| Action | Fee |
| --- | --- |
| Deposit LP token or NFT | 0% |
| Deposit both underlying tokens (no swap) | 0% |
| Deposit other token (swap takes place) | 0.09% |
| Cross-chain deposit (`BridgeDepositFee`) | 0.09% |
| Withdraw LP token or NFT | 0% |
| Withdraw to both underlying tokens (no swap) | 0% |
| Withdraw to single token (swap takes place) | 0.09% |
| Cross-chain withdraw (`BridgeWithdrawFee`) | 0.09% (plus 0.9% on harvested rewards) |
| Move between farms (`CrossFarmMoveStrategy`) | 0.01% of position (plus 0.9% on harvested rewards) |
| Move NFT position (`NftFarmStrategy.move`) | Same tiered fee as rebalance (`0.01%` / `0.03%` / `0.05%`) plus 0.9% on harvested rewards |

The `0%` no-swap rows apply to `Withdraw` (and `simpleExit`). Combined `Exit` (harvest + withdraw) actions always charge `0.09%` on the withdrawn position plus the harvest fee on collected rewards, even when exiting without a swap.

### Position Management and Automation

| Action | Fee |
| --- | --- |
| Harvest | 0.9% of rewards |
| Compound | 0.9% of rewards |
| Rebalance (`<=0.05%` fee pool) | 0.01% of position |
| Rebalance (`<=0.3%` fee pool) | 0.03% of position |
| Rebalance (higher fee pool) | 0.05% of position |
| [Auto-Harvest](automation/harvest.md) | 1.2% of rewards |
| [Auto-Compound](automation/compound.md) | 1.8% of rewards |
| [Auto-Rebalance](automation/rebalance.md) | Same position fee as manual rebalance; 1.2% on collected rewards |
| [Auto-Exit](automation/exit.md) | 0.09% of position plus 1.2% on collected rewards |

### Swaps (`/swap`)

External DEX aggregator routes on [vfat.io/swap](https://vfat.io/swap) have no fixed vfat interface fee (aggregator-specific protocol or partner/surplus settings may still apply depending on deployment configuration). Routes executed through vfat's own `SwapRouter` or `BridgeRouter` — including plain `BridgeRouter` bridges, while direct Stargate V2 routes carry none — charge a **0.01%** (1 bp) router fee, deducted in validated quoted outputs. Bridge relayer and messaging fees (Across, Stargate/LayerZero, Hyperlane) are shown on the route.

### Automation Gas Billing

For regular single-position automation, the keeper runs in fee mode by default and pays network gas out of protocol fees, skipping runs when the fee portion cannot cover gas. Funding a [Prepaid Gas Account](automation/gas-account.md) lets those runs fall back to paying metered gas from your prepaid balance when fees fall short; multi-compound, Liquidity Book (Bin), Ekubo, and Metric automation debit an enabled Gas Account on every run. Strategy fees still apply; prepaid gas does not waive or reduce them.

### Token Transfer Taxes

Some tokens charge their own fee on every transfer. That tax is taken by the token contract, not vfat, and applies per transfer hop on top of the fees above. Where vfat has a recorded rate, it displays a tax badge on pools, pickers, and quotes.
