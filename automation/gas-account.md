---
label: Prepaid Gas Account
order: 10
---

# Prepaid Gas Account

`GasAccount` (shown as **Automation gas** in the app's Automation window; deployed as `TempoGasAccount` on Tempo) is a standalone per-chain contract that holds a prepaid gas balance for your Sickle. Because it is separate from individual Sickle proxies, existing positions can opt in without deploying a new Sickle or migrating liquidity.

### How Billing Works

On-chain, `Automation.executeFor` debits `GasAccount` on every operation whenever a Sickle has a non-zero `maxChargeableFee`, with no on-chain fee-vs-gas check. Whether a run uses fee mode or your prepaid balance is therefore controlled by keeper routing and the strategy's entrypoint:

- Regular single-position automation (compound, harvest, rebalance, and exit) uses fee-first keeper routing: if the action's fee covers estimated network gas, the keeper executes on the typed fee-mode path and does **not** debit your `GasAccount`. When fees fall short, it falls back to metered `Automation.executeFor`.
- Generic-only automation — multi-compound (compounding into another position or from multiple sources), Liquidity Book (Bin), Ekubo, and Metric — runs exclusively through `Automation.executeFor` and **debits your `GasAccount` on every run** once a non-zero cap is set, even if strategy fees would have covered gas.

Each metered debit covers strategy execution gas plus a fixed per-chain adapter overhead and any rollup L1 data fee via the chain's `GasCostAdapter` (or a quoted gas charge on Monad, Peaq, and Tempo). Prepaid gas removes only the requirement that protocol fees cover gas; strategy fees (see [Fees](../fees.md)) and reward minimums (`$50` for [Auto-Harvest](harvest.md); optimal threshold for [Auto-Compound](compound.md)) still apply.

### Funding and Withdrawing

`GasAccount` holds the chain's native gas token (such as ETH) on standard chains; on Tempo, `TempoGasAccount` holds `pathUSD` (native `deposit` is disabled). Anyone can top up a Sickle's balance (`deposit` on native-gas chains, or `depositToken` on Tempo after approving `pathUSD`), and the app offers presets sized for roughly `10`, `25`, or `50` sample rebalances at current gas prices plus custom amounts. Only the Sickle owner can withdraw (`withdraw`) unused funds at any time with no lockup.

### Per-Operation Fee Cap (`maxChargeableFee`)

`maxChargeableFee` controls both opt-in and per-operation spend in `GasAccount.charge`:

- `0` (default): gas-account mode is disabled and your Sickle remains in fee-only mode (even if a balance is deposited).
- Non-zero amount: enables gas-account mode and reverts any single `executeFor` operation whose metered gas charge exceeds that cap. Setting a cap below the cost of one rebalance will cause rebalances to be skipped.
- No cap (UI default when enabling without a per-run limit): stores `type(uint256).max`, so your deposited balance is the only ceiling.

### Minimum Charge Interval (Cadence)

Reward actions (auto-harvest, auto-compound, and multi-compound) require an on-chain minimum charge interval (`minChargeInterval`, default 1 hour in the UI) per `(Sickle, permission)` before `GasAccount` allows a charge. This rate-limits how often prepaid gas can be spent on reward actions; it is a spending brake, not a fixed schedule. Rebalance and exit actions do not require a cadence interval.

### Billing by Action Path

| Action path | Billing when `GasAccount` is enabled |
| --- | --- |
| Regular single-position auto-rebalance, auto-exit, auto-compound, and auto-harvest | Keeper tries fee mode first; falls back to metered `GasAccount` debit when fees fall short |
| Multi-compound, Liquidity Book (Bin), Ekubo, and Metric automation | Always routes through `Automation.executeFor` and debits `GasAccount` on every run |
| Sickles with rebalance/deposit callbacks on `Automation`, or chains without consent-aware `Automation` / `GasAccount` | Fee mode only (never debits `GasAccount`) |
