---
label: Auto-Exit
order: 20
---

# Automatic Exit

Auto-Exit closes a position automatically once the pool crosses a configured exit trigger, acting as an automated stop-loss or take-profit.

### Supported Position Types

Auto-Exit is configured per position on chains where the corresponding Sickle registries are deployed:

- Concentrated-liquidity NFT and ERC6909 positions (`NftSettingsRegistry`)
- Fungible LP positions (`PositionSettingsRegistry`)
- Liquidity Book (discrete-bin) positions (`BinSettingsRegistry`)
- Ekubo positions (`EkuboSettingsRegistry`)

### Triggers and Output Tokens

Choose **Lower** (exit if price drops below the trigger), **Upper** (exit if price rises above the trigger), or **Both**:

- Concentrated-liquidity and Ekubo positions store tick triggers (`triggerTickLow`, `triggerTickHigh`) snapped to pool tick spacing.
- Fungible LP positions store pool price triggers (`triggerPriceLow`, `triggerPriceHigh`, with selectable base and quote tokens on multi-token pools) and can also enforce low-reserve triggers (`triggerReservesLow`).
- For Liquidity Book (Bin) positions, the lower trigger qualifies when the pool's active bin is more than `exitBufferBelow` bins below the position's lowest configured bin. The upper trigger qualifies when the active bin is more than `exitBufferAbove` bins above the highest configured bin.
- Each trigger side has its own output token (`exitTokenOutLow`, `exitTokenOutHigh`), defaulting to the chain's native token.

When both triggers are enabled, the lower trigger must stay strictly below the upper trigger.

### Slippage, Price Impact, and Exit Delay

Open **Advanced settings** to set the maximum **Slippage** (`slippageBP`) and **Price impact** (`priceImpactBP`) for the exit swap.

On chains with `ExitDelaySettingsRegistry`, a separate **Delay before exiting (minutes)** field accepts `0` to `255` minutes (`0` adds no wait) for NFT, fungible LP, and Liquidity Book positions (Ekubo positions do not have an exit delay). The position must remain continuously past its trigger for that duration before qualifying; returning inside resets the timer.

### On-Chain Enforcement, Timing, and Fees

On-chain `validateExitFor` checks that `autoExit` is enabled and that the position's configured trigger condition (tick, price/reserves, or bin buffer) has been met. For Liquidity Book positions, it also requires withdrawal of the full balance from each bin with withdrawable liquidity in the configured range. Slippage, price impact, and exit delay are enforced off-chain by the keeper when quoting and simulating the route.

A trigger price determines when the position becomes eligible to exit — it is **not** a guaranteed execution price. Execution still requires a quote within your slippage and price-impact limits, plus either fee coverage or [Prepaid Gas Account](gas-account.md) funds to pay network gas.

Auto-Exit carries a `0.09%` withdrawal fee on the position plus `1.2%` on collected rewards; see [Fees](../fees.md).
