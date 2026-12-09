---
label: APRs
order: 20
---

# APRs

The APR displayed for a deposit option combines its available reward and swap-fee components.

### Pools vs Farms

Pools without staking (**Unstaked**) earn swap fees only (**Fee APR**). Staked positions (**Farms**) earn token incentives (**Reward APR**), and earn swap fees only when the underlying protocol passes swap fees to staked liquidity. Protocols that redirect swap fees to voters (such as Aerodrome and Velodrome gauges) pay token rewards only to staked positions.

### Reward APR

Reward APR annualizes current per-second token emissions (plus eligible off-chain incentives such as Merkl) at current token prices over the eligible staked/rewarded liquidity. Protocols usually update emission rates on fixed epochs — for example, Aerodrome updates rates weekly every Thursday at 00:00 UTC — and rates remain fixed until the next epoch.

### Fee APR

Fee APR is based on swap fees, which accrue only when trades occur in the pool. vfat generally annualizes the previous 7 days of pool swap fees (or the pool's age since creation, with a 1-day minimum, for pools younger than 7 days) over eligible liquidity; some pools use a 24h window (`Fee APR (24h)`), and Uniswap V4 pools use a recorded fee-return replay. Because past volume may not match future volume, Fee APR is an estimate. If fee data is temporarily unavailable, positions with active token rewards show rewards-only APR (and show unavailable only when no APR component is available; Uniswap V4 position previews treat missing fee data as `0`).

### Concentrated Liquidity (CL) APR

For concentrated-liquidity pools, the displayed reward and fee APR is an **in-range (active-liquidity) rate**, not a whole-pool return over total TVL. Swap fees and concentrated gauge emissions go only to liquidity active at the current price tick, so vfat scales annual earnings by a position's share of active/rewarded liquidity at the current tick rather than dividing by total staked TVL.

Because a narrower tick range packs more liquidity per dollar around the current price, tighter ranges display a higher in-range APR while the price stays inside the range — and earn `0%` while out of range. Realized returns across total staked TVL are usually lower than the headline in-range APR because out-of-range positions dilute total TVL, and any active position faces time out of range, rebalancing costs, and impermanent loss.

Where each figure comes from:

| Surface | What it measures |
| --- | --- |
| Yield table APR column (**Avg APR**, **Max APR**, etc.) | Estimated in-range APR for the pool's average range width by default; the column header updates to match your **APR Options** mode (**Average**, **Narrowest**, **Custom (ticks)**, or **Custom (%)**) |
| Pool details (**Fee APR**) | Whole-pool swap fee rate without token rewards or range narrowing |
| Deposit and position forms (**APR**) | Estimated in-range APR for your exact selected tick range and deposit size |

In **APR Options** you can toggle simple **APR** vs compounded **APY**, and for Custom (%) choose **Real range** (rounded outward to valid pool ticks) or **Normalized** (exact percentage around the current price for cross-pool comparison). Headline APRs above 10,000% display as `>10,000%`.
