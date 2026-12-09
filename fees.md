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
| Move between farms (`FarmMoveFee`) | 0.01% of position (plus 0.9% on harvested rewards) |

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
| [Auto-Exit](automation/exit.md) | Standard withdrawal fee (0% no swap, 0.09% with swap) plus 1.2% on collected rewards |

### Swaps (`/swap`)

External DEX aggregator routes on [vfat.io/swap](https://vfat.io/swap) carry **0%** extra vfat fee; quoted output reflects the aggregator's net return. Routes executed through vfat's own `SwapRouter` or `BridgeRouter` carry a **0.01%** (1 bp) router fee, already deducted in the quoted output so routes compare directly. Bridge relayer and messaging fees (Across, Stargate/LayerZero, Hyperlane) are shown on the route.

### Automation Gas Billing

By default, automation runs in fee mode: the keeper pays network gas out of protocol fees and skips runs when fees do not cover gas. Funding a [Prepaid Gas Account](automation/gas-account.md) lets eligible runs pay metered gas from your prepaid balance when protocol fees fall short. Strategy fees still apply; prepaid gas does not waive or reduce them.

### Token Transfer Taxes

Some tokens charge their own fee on every transfer. That tax is taken by the token contract, not vfat, and applies per transfer hop on top of the fees above. Where vfat has a recorded rate, it displays a tax badge on pools, pickers, and quotes.
