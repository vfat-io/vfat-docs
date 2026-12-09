---
label: Prepaid Gas Account
order: 10
---

# Prepaid Gas Account

`GasAccount` (shown as **Automation gas** in the app's Automation window) is a standalone per-chain contract that holds a prepaid gas balance for your Sickle. Because it is separate from individual Sickle proxies, existing positions can opt in without deploying a new Sickle or migrating liquidity.

### How Fallback Billing Works

Automation always checks fee-funded economics first:

1. If an action's protocol fee already covers the estimated network gas cost, the keeper runs it in normal fee mode and does **not** debit your `GasAccount`.
2. If protocol fees fall short (for example, on smaller positions or higher-gas chains), the keeper routes the action through metered generic execution (`Automation.executeFor`) and debits the actual metered transaction cost (including rollup L1 data fees via the chain's `GasCostAdapter`) from your `GasAccount`.

Prepaid gas removes only the requirement that protocol fees cover gas. Strategy fees still apply unchanged (see [Fees](../fees.md)), and reward minimums still apply (`$50` for [Auto-Harvest](harvest.md); optimal threshold for [Auto-Compound](compound.md)).

### Funding and Withdrawing

`GasAccount` holds the chain's native gas token (such as ETH) on standard chains, or `pathUSD` on Tempo. Anyone can top up a Sickle's balance (`deposit` on native-gas chains, or `depositToken` on Tempo after approving `pathUSD`), and the app offers quick presets sized for roughly `10`, `25`, or `50` sample rebalances at current gas prices plus custom amounts. Only the Sickle owner can withdraw (`withdraw`) unused funds at any time with no lockup.

### Per-Transaction Fee Cap (`maxChargeableFee`)

`maxChargeableFee` controls both opt-in and per-operation spend:

- `0` (default): gas-account fallback is disabled and your Sickle remains in fee-only mode (even if a balance is deposited).
- Non-zero amount: enables gas-account fallback and rejects any single automated transaction whose metered gas charge exceeds that cap. Setting a cap below the cost of a single rebalance will cause rebalances to be skipped.
- No cap (UI default when enabling without a per-run limit): stores `type(uint256).max`, so your deposited balance is the only ceiling.

### Minimum Charge Interval (Cadence)

Reward actions (auto-harvest, auto-compound, and multi-compound) require an on-chain minimum charge interval (`minChargeInterval`, default 1 hour in the UI) per `(Sickle, permission)` before `GasAccount` allows a charge. This rate-limits how often prepaid gas can be spent on reward actions; it is a spending brake, not a fixed schedule. Rebalance and exit actions do not require a cadence interval.

### Metered vs Fee-Only Actions

Whether an action can draw from `GasAccount` depends on the execution path:

| Path | Billing |
| --- | --- |
| Regular-Sickle generic actions via `Automation.executeFor` (auto-rebalance, auto-exit, auto-compound / multi-compound, auto-harvest, plus bin/Ekubo generic routes on chains with `GasAccount` + `GasCostAdapter`) | Fee mode first; falls back to metered `GasAccount` debit when fees fall short |
| Legacy typed routes, callback-owning vault Sickles, and chains without consent-aware `Automation` / `GasAccount` | Fee mode only (never debits `GasAccount`) |
