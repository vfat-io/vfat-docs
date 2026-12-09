---
label: Auto-Compound
order: 40
---

# Automatic Compound

Auto-Compound automatically reinvests a position's rewards at an estimated optimal frequency.

On each run, the keeper estimates a reward threshold from position size, APR, and current gas cost, testing different intervals until it finds the highest net return. Once accrued rewards reach that threshold, auto-compound executes.

You can compound back into the same position or route rewards into another eligible position in your Sickle on the same chain (including eligible off-chain rewards such as Merkl).

There is a 1.8% auto-compound fee on rewards. By default the keeper pays network gas from this fee and waits until the fee covers gas. With a funded [Prepaid Gas Account](gas-account.md), eligible runs whose fees fall short pay metered gas from your prepaid balance instead (subject to your per-op cap and minimum charge interval); the 1.8% fee and reward threshold still apply.

The setting can be enabled in two places:

1. When opening a new position:

![New Position](../img/automation/compound-new-position.png)

2. In the position's automation settings (Compound / Rewards):

![Compound Tab](../img/automation/compound-tab.png)

Auto-Compound is configured per position and requires chain-level Automation approval (plus action consent where supported). Chain-wide automation can be toggled off anytime in the Automation window.

Auto-Compound and [Auto-Harvest](harvest.md) are mutually exclusive; only one can be enabled per position.
