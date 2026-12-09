---
label: Auto-Harvest
order: 30
---

# Automatic Harvest

Auto-Harvest claims your position's rewards automatically once they are worth at least $50.

There is a 1.2% auto-harvest fee on rewards. In default fee mode, the keeper checks that the automation portion of this fee (0.3% of rewards) covers network gas — meaning the effective threshold can be higher than $50 when gas is expensive. With a funded [Prepaid Gas Account](gas-account.md), eligible runs whose fees fall short pay metered gas from your prepaid balance instead (subject to your per-op cap and minimum charge interval); the $50 minimum and 1.2% fee still apply.

The setting can be enabled in two places:

1. When opening a new position:

![New Position](../img/automation/harvest-new-position.png)

2. In the position's automation settings (Harvest / Rewards):

![Harvest Tab](../img/automation/harvest-tab.png)

You can keep the original reward tokens or convert them to a token of your choice:

![Convert Rewards](../img/automation/harvest-convert-rewards.png)

Auto-Harvest is configured per position and requires chain-level Automation approval (plus action consent where supported). Chain-wide automation can be toggled off anytime in the Automation window.

Auto-Harvest and [Auto-Compound](compound.md) are mutually exclusive; only one can be enabled per position.
