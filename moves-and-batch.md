---
label: Moves & Batch Actions
order: 80
---

# Moves and Batch Actions

Portfolio supports migrating positions between pools, bringing wallet-held positions into your Sickle, and acting on groups of positions at once.

### Moving Positions

From a Sickle position's **Move** tab in [Portfolio](portfolio.md), you can migrate the position into another pool or farm on the same chain in one transaction (for example, moving to a different fee tier or protocol). Select the target pool under **Move into**, set the new range and optional [Automation](automation/index.md), and confirm slippage, price impact, and max dust.

Moving carries a `0.01%` move fee on position value (`FarmMoveFee`) plus `0.9%` on harvested rewards (see [Fees](fees.md)). Metric, Balancer V3, and Mento positions do not support Move.

#### Multi-Position Move

Group positions in Portfolio and open the group **Move** tab to combine up to 5 source positions (plus up to 5 optional wallet tokens) on the same chain into one destination position in a single transaction.

#### Move Wallet Positions into Your Sickle

Filter Portfolio by **Can move** to find positions held directly in your wallet (outside your Sickle). Moving a position into your Sickle deploys your Sickle on that chain if needed, unstakes and claims accrued rewards to your wallet for staked positions, and preserves the tick range on concentrated-liquidity NFTs. You can optionally enable automation during the move.

### Batch (Group) Actions

Group the Portfolio table (for example by chain, protocol, or status) and select a group header to act on multiple positions together. Groups spanning multiple chains split into one tab per chain, with each chain signed separately.

| Group Tab | How it executes | Defaults and limits |
| --- | --- | --- |
| **Harvest** | One transaction per chain/wallet | Positions with `> $1` in rewards start ticked; keep reward tokens or convert to one token |
| **Compound** | One transaction per chain/wallet | Compounds selected positions (`> $1` rewards ticked by default, including eligible off-chain rewards) into one destination position in your Sickle on that chain |
| **Move** | One transaction per chain/wallet | Combines up to 5 source positions and up to 5 wallet tokens into one target position |
| **Exit** | One atomic transaction per chain/wallet (all succeed or all revert) | Largest 5 positions ticked by default when exiting to one token, or largest 10 when exiting to underlying tokens with no swaps |
| **Rebalance** | Sequential transactions (one signature per position) | Lists out-of-range positions furthest out first; positions with active auto-rebalance start unticked |
| **Move to vfat account** | Sequential transactions (one per position) | Moves wallet-held positions into your Sickle without automation |
| **Swap** | Batch or sequential wallet swaps | Swaps multiple wallet tokens into one token on the same chain, or swaps to USDC and bridges to another chain |

When a group includes multiple wallets, runs proceed wallet by wallet, starting with the active wallet; a failure on one wallet does not block the rest. Some specialized position types (such as Ekubo, Liquidity Book, and Metric) run from their own position panes instead of batch tabs. Smart-account wallets supporting EIP-5792 can bundle back-to-back steps (such as approval + action) into one signature.
