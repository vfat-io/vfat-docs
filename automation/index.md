---
label: Automation
order: 85
---

# Automation

Sickle supports four forms of automation:

- [Auto-Harvest](harvest.md): claims rewards once they pass the minimum threshold and sends them to your wallet, optionally converted to one token.
- [Auto-Compound](compound.md): reinvests rewards into the same position or another position on the same chain at an estimated optimal frequency.
- [Auto-Rebalance](rebalance.md): moves a concentrated-liquidity position into a new range once its trigger and delay conditions are met.
- [Auto-Exit](exit.md): closes a position when the pool price crosses a lower or upper trigger you set.

### Enabling Automation

Two approvals are required on each chain:

1. Enable Automation on the chain (authorizing vfat's `Automation` contract to act on your Sickle, plus per-action consent where supported).
2. Save per-position rules when opening a position or from its automation settings in [Portfolio](../portfolio.md).

Auto-Harvest and Auto-Compound are mutually exclusive per position (configured under **Rewards** in the UI).

### How Gas Is Paid

By default, automation runs in fee mode: the keeper pays network gas out of protocol fees and skips runs whose fees do not cover gas. Funding a [Prepaid Gas Account](gas-account.md) lets regular single-position runs fall back to prepaid gas when fees fall short (while multi-compound, Liquidity Book, Ekubo, and Metric automation debit an enabled Gas Account on every run). Strategy fees still apply; see [Fees](../fees.md).
