---
label: Support & Status
order: 10
---

# Support and Status

### Support Tickets (`/support`)

You can open a support ticket directly from a failed transaction or action pane, or via **Need help?** in the help menu, footer, or [vfat.io/support](https://vfat.io/support) for general issues (missing or incorrect positions, failed or stuck transactions, swaps or bridges, automation, balances and prices, or wallet problems).

Tickets attach relevant session diagnostics automatically so you do not have to reconstruct the failure by hand: recent transaction steps, hashes, errors, failed API request IDs, connected/watched wallets, delayed chains, pending bridges, and browser/app version. Any RPC URL in an error is stripped to its host and port. Everything included is shown in the form before submission, and nothing is sent until you click **Create ticket**.

[vfat.io/support](https://vfat.io/support) lists **Active** and **Closed** tickets for every wallet in your wallet center (connected or watched). Reading a ticket requires no signature. Creating a ticket, posting a reply (up to 4,000 characters, with screenshot paste), closing a ticket, or reopening it requires signing a message with the ticket's wallet (no on-chain transaction). Only creating, replying, and reopening require a bot check. Closed tickets are automatically deleted after 30 days.

For product ideas and general feature requests, use the feedback board at [vfat.fdback.io](https://vfat.fdback.io).

### Data Freshness (`/status`)

[vfat.io/status](https://vfat.io/status) (**Data freshness**) reports the indexing status of every supported chain. Top counters summarize total chains, **Healthy chains**, **Delayed chains**, and **Last updated**. Each chain card shows whether it is **Healthy** or **Delayed** and how far behind chain head indexed data sits, sorted worst-first.

The status dot in the bottom-left footer reflects overall freshness across chains — green when all chains are healthy, amber when one or more chains are delayed, and grey while measurements are loading — and opens `/status` on click. Check `/status` if balances, prices, or a recently confirmed transaction appear behind.
