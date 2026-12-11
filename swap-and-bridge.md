---
label: Swap & Bridge
order: 90
---

# Swap and Bridge

[vfat.io/swap](https://vfat.io/swap) compares same-chain DEX swap routes and cross-chain bridge routes side by side.

### Same-Chain Swaps

Enter the token and amount under **You pay** and the target token under **You receive**. vfat queries multiple DEX aggregators and vfat's own router in parallel and ranks routes from highest to lowest quoted output.

Configure slippage and price-impact limits before signing; routes above your price-impact limit require explicit confirmation. Wrapping or unwrapping native gas tokens (such as ETH and WETH) executes directly without an aggregator.

External DEX aggregator routes have no fixed vfat interface fee. Aggregator-specific protocol fees and partner or surplus settings may apply depending on the deployment. vfat's `SwapRouter` charges a **0.01%** (1 bp) router fee. The deduction appears in the quoted output only after quote validation. See [Fees](fees.md).

When viewing multiple wallets in [Portfolio](portfolio.md), you can pick a token from any wallet. The transaction window switches or connects the paying wallet first.

### Cross-Chain Swaps and Bridging

Select a different destination chain at the top of the swap form to bridge tokens across supported networks via Across, Stargate (LayerZero), or protocol-native bridges:

| Provider | What it routes | Notes |
| --- | --- | --- |
| Across | Direct transfers and cross-chain swaps | Delivers automatically; no manual claim required |
| Stargate (LayerZero) | Supported ERC-20 and native transfers | Shows LayerZero native messaging fee separately; keep native gas on the source chain |
| Aero (`xAERO`) | 1:1 redeem of `xAERO` to Base `AERO` (or 2-step redeem + swap/bridge from Base) | Burns `xAERO` (no approval); Hyperlane messaging fee paid on source chain; 2-step routes need ETH on Base for the second signature |
| Velodrome (`xVELO`) | 1:1 bridge between OP Mainnet `VELO` and supported chain `xVELO` | Hyperlane messaging fee paid in source native gas |

Routes through vfat's `BridgeRouter`, including plain bridges, carry the same **0.01%** router fee. The deduction appears in the quoted output only after quote validation. Direct Stargate V2 routes have no vfat router fee. Bridge relayer and messaging fees are shown on the route.

Open **Bridge history** beside **Routes** to track indexed transfers, source and destination transaction links, and delivery status. If a destination swap fails after an Across fill, **Bridge history** offers **Swap delivered tokens** with a fresh quote. If you close the tab during a two-step `xAERO` route, the delivered `AERO` stays in your Base wallet and **Bridge history** links back to finish the second step.

### Cross-Chain Deposits and Withdrawals

On supported farms in [Yield](yield.md), open **Deposit asset** and use the chain filter to fund a new position from a token on another chain. You sign the destination authorization and source bridge transaction, and the bridge executes the deposit into your destination Sickle on delivery (carries the `0.09%` `BridgeDepositFee` plus bridge/messaging fees).

The transaction dialog tracks source confirmation and destination deposit delivery separately. If the destination deposit fails and refunds tokens to your wallet on the destination chain, the dialog links the refund transaction so you can retry directly from that balance. Automation can be bundled with a cross-chain deposit only if your destination Sickle already has current automation approval and action consent; otherwise configure automation on the destination chain after delivery.

To exit multiple wallet tokens to another chain, group the tokens in [Portfolio](portfolio.md) and choose a destination chain in the group **Swap** tab (tokens swap to USDC on the source chain and bridge once per wallet). At the contract layer, `BridgeWithdrawStrategy` also supports cross-chain withdrawals (`0.09%` withdrawal fee plus `0.9%` on harvested rewards).
