---
label: Auto-Rebalance
order: 50
---

# Automatic Rebalance

When a concentrated-liquidity (CL) position goes out of range, rebalancing withdraws the single remaining token, swaps part of it for the other token, and mints a new in-range position.

Auto-Rebalance monitors out-of-range positions in a loop. When trigger conditions are met, the keeper requests quotes across supported aggregators and simulates the transaction. If the simulated dust, slippage, and price impact are within your configured limits, the rebalance executes; otherwise it retries on the next loop.

In default fee mode, auto-rebalance runs only when the protocol rebalance fee covers the estimated gas cost (including L1 data fees on rollups). The minimum position size therefore varies with live gas prices and the rebalance fee rate for the pool's fee tier (`0.01%`, `0.03%`, or `0.05%`; Liquidity Book positions use a bin-step rate); the app displays the current estimate in the deposit and position forms. Funding a [Prepaid Gas Account](gas-account.md) removes this fee-coverage gate so eligible rebalances pay metered gas from your prepaid balance instead of being skipped.

By default, the replacement position keeps the same width and the same ratio of tick spaces below to tick spaces above the active tick (for example, -100 / +300 ticks remains -100 / +300 after rebalancing). Auto-Rebalance settings migrate automatically onto the replacement position.

Enabling Auto-Rebalance can be done in two places:

1. When opening a new position:

![New Position](../img/automation/rebalance-new-position.png)

2. In the Rebalance / Automation settings of an active CL position (whether in range or out of range):

![Rebalance Tab](../img/automation/rebalance-tab.png)

## Required Configuration

### Rewards

![Rewards](../img/automation/rebalance-rewards.png)

Accumulated rewards can be compounded into the new position or harvested to your wallet (kept as-is or converted to a chosen token). Reward handling during auto-rebalance carries the 1.2% automated harvest fee on top of the position rebalance fee (see [Fees](../fees.md)).

### Dust, Slippage, Price Impact, and Delay

![Dust-Slippage-Impact](../img/automation/rebalance-dust-slippage-impact.png)

#### Dust

Due to swap rounding and price movement, a small portion of tokens may be left over after minting the new position. Dust is not lost — it is returned to your wallet. Set the maximum percentage of dust allowed (default `1%`). If simulated dust exceeds this limit, the keeper skips the attempt and retries later.

#### Slippage

Slippage is the percentage difference between expected price and execution price on the swap (for example, expected 3000 vs executed 3015 is `0.5%`). If price moves beyond your limit, the rebalance reverts or is skipped and retried.

#### Price Impact

Price impact is the estimated price difference between the token sold and token bought for the swap size. If the quoted price impact exceeds your limit, the keeper skips the attempt and retries later.

#### Rebalance Delay (`delayMin`)

Rebalance delay sets how many continuously observed minutes (`0` to `255`; UI presets `0`, `1`, `5`, `15`, `60`, default `0`) the pool price must remain outside your rebalance range (including any configured buffer) before the keeper executes a rebalance. If price returns inside range before the timer finishes, the timer resets. Setting `0` adds no wait.

## Advanced Configuration

Without advanced settings, auto-rebalance triggers whenever the position is out of range.

### Buffer

![PositiveBuffer](../img/automation/rebalance-buffer-positive.png)

A positive buffer adds a margin outside the position range where rebalancing is held off. For a 3000–3300 position, a `1%` lower buffer holds off rebalancing between 2970 and 3000, and a `1%` upper buffer holds off between 3300 and 3333. Buffers are relative and stay proportional after each rebalance.

Negative buffers are also allowed:

![Negative Buffer](../img/automation/rebalance-buffer-negative.png)

A `-1%` lower buffer on a 3000–3300 position triggers rebalancing below 3030 (while still in range), and a `-1%` upper buffer triggers above 3267.

### Cutoff (Stop Loss)

![Stop Loss](../img/automation/rebalance-stop-loss.png)

Cutoff (stop loss) sets fixed absolute prices below or above which auto-rebalance stops running (for example, 2700 lower and 3600 upper). Cutoffs stay fixed across rebalances and snap to the nearest valid tick. Crossing a cutoff pauses rebalancing without closing the position; if you want the position closed automatically at a price level, use [Auto-Exit](exit.md).

### Combined Example

For a 3000–3300 position with `1%` buffers and cutoffs at 2700 and 3600:

- Rebalance triggers in `2700–2970` and `3333–3600` (after any configured delay).
- Rebalance does not run in `0–2700`, `2970–3000`, `3300–3333`, or `3600+`.

## On-Chain vs Keeper Enforcement

`NftSettingsRegistry` stores all rebalance settings on-chain, but not every field is checked by the smart contracts at execution time:

| Check | Where enforced | Notes |
| --- | --- | --- |
| Authorization, consent, and position opt-in | On-chain (`Automation`, `NftSettingsRegistry`) | Requires automator permission, owner consent, and `autoRebalance == true` |
| Trigger ticks and buffers (`bufferTicksBelow`, `bufferTicksAbove`) | On-chain (`NftSettingsRegistry.validateRebalanceFor`) | Reverts if current pool tick is still inside the buffered range |
| Cutoff ticks (`cutoffTickLow`, `cutoffTickHigh`) | On-chain (`NftSettingsRegistry.validateRebalanceFor`) | Reverts if current pool tick is at or outside the cutoff ticks |
| Position drain, destination pool, and shift range geometry | On-chain (`NftFarmStrategy`, `ShiftMath`) | Replacement must drain the old position, stay on the pinned pool, and match exact shift ticks in shift mode |
| Prepaid gas cap, balance, and cadence | On-chain (`GasAccount`) | Cadence is checked pre-call where required; cap and balance are checked in `GasAccount.charge` after the strategy call, reverting the operation if exceeded |
| `dustBP`, `slippageBP`, `priceImpactBP`, `delayMin` | Off-chain (keeper) | Stored on-chain as advisory policy and migrated across rebalances, but not read by execution contracts; swap and mint minimums come from keeper-supplied calldata |
