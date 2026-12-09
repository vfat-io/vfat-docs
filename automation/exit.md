---
label: Auto-Exit
order: 20
---

# Automatic Exit

Auto-Exit closes a position automatically once the pool price crosses a lower or upper trigger you set, acting as an automated stop-loss or take-profit.

### Supported Position Types

Auto-Exit is configured per position and supported on chains where the corresponding Sickle registries are deployed for:

- Concentrated-liquidity NFT and ERC6909 positions (`NftSettingsRegistry`)
- Fungible LP positions (`PositionSettingsRegistry`)
- Liquidity Book (discrete-bin) positions (`BinSettingsRegistry`)
- Ekubo positions (`EkuboSettingsRegistry`)

### Triggers and Output Tokens

Choose **Lower** (exit if price drops below the trigger), **Upper** (exit if price rises above the trigger), or **Both**:

- On concentrated-liquidity positions, triggers are stored as pool ticks (`triggerTickLow`, `triggerTickHigh`) and snap to the pool's tick spacing.
- On fungible LP positions, triggers are stored as pool prices (`triggerPriceLow`, `triggerPriceHigh`). For pools with more than two tokens, you select the base and quote token pair the triggers track.
- Each trigger side has its own output token (`exitTokenOutLow`, `exitTokenOutHigh`), defaulting to the chain's native token.

When both triggers are enabled, the lower trigger must stay strictly below the upper trigger.

### Execution Bounds and Exit Delay

In **Advanced settings**, set the maximum **Slippage** (`slippageBP`) and **Price impact** (`priceImpactBP`) for the exit swap. On chains with `ExitDelaySettingsRegistry`, you can also set an **Exit delay** from `0` to `255` minutes (`0` adds no wait): the pool price must stay continuously beyond the trigger for that duration before the exit qualifies, and returning inside resets the timer.

### On-Chain Enforcement, Timing, and Fees

On-chain `validateExitFor` checks that `autoExit` is enabled and that the pool tick or price has crossed your configured trigger. Slippage, price impact, and exit delay are enforced off-chain by the keeper when quoting and simulating the route.

A trigger price determines when the position becomes eligible to exit — it is **not** a guaranteed execution price. Execution still requires a quote within your slippage and price-impact limits, plus either fee coverage or [Prepaid Gas Account](gas-account.md) funds to pay network gas.

Auto-Exit carries the standard withdrawal fee (`0%` if no swap takes place, `0.09%` when swapping to the chosen exit token) plus `1.2%` on collected rewards; see [Fees](../fees.md).
