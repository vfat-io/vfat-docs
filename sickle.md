---
label: Sickle
order: 40
---

# Sickle

[Sickle](https://basescan.org/address/0xFfF75D099baeE29F447866bC5299Cd67C04761C8#code#F1#L1) is a self-custodied smart contract wallet (similar to DSProxy) deployed for each vfat.io user per chain to hold and manage yield positions. In the app UI it is shown as your **vfat account**; block explorers and audit reports use the contract name **Sickle**.

It is deployed by [SickleFactory](https://basescan.org/address/0x71D234A3e1dfC161cc1d081E6496e76627baAc31#code#F1#L1) the first time you open a position on a chain. Only your wallet controls it.

Sickle exposes a gated [Multicall](https://basescan.org/address/0xFfF75D099baeE29F447866bC5299Cd67C04761C8#code#F3#L41) function that batches actions (swapping, adding liquidity, staking, claiming) into one transaction. Only strategies registered in [SickleRegistry](https://basescan.org/address/0x2Ef5EAFA8711E2441Bd519EED5d09F8DFEf2Ecf3#code#F1#L1) can call it, and they can only target contracts also registered in [SickleRegistry](https://basescan.org/address/0x2Ef5EAFA8711E2441Bd519EED5d09F8DFEf2Ecf3#code#F1#L33).

### Strategy Families

Strategies are stateless multicall recipes. Manual entrypoints operate on the caller's own Sickle (or deploy one on first `deposit`), while `*For` entrypoints allow an approved automation contract to act within owner-configured settings. Live public strategies include (Base links shown as examples; addresses and availability vary by chain):

- [FarmStrategy](https://basescan.org/address/0xeae9d0c80ca626d2b0eb61B13d0c5d8F24ebFE3e#code): fungible LP positions (`deposit`, `increase`, `withdraw`, `harvest`, `compound`, `exit`, plus swap-free `simple*` entrypoints).
- [NftFarmStrategy](https://basescan.org/address/0x3F881fe1496371b9FA0784CA37C1e3ABaE81234A#code): concentrated-liquidity NFT positions (`deposit`, `increase`, `decrease`, `withdraw`, `harvest`, `compound`, `exit`, `rebalance`, `move`, plus swap-free `simple*` entrypoints).
- `BinFarmStrategy`: Liquidity Book (discrete-bin) positions on supported chains (such as Ethereum, Arbitrum, and Avalanche).
- [EkuboFarmStrategy](https://basescan.org/address/0x7b9C0ae17d106fda49b7428334A9FF6894BdaEe8#code): Ekubo concentrated-liquidity positions.
- [CrossFarmMoveStrategy](https://basescan.org/address/0xb56d4166Cf5A6525378cd836022981054afAD600#code): moves one or more positions into another pool or farm on the same chain in a single transaction.
- [MultiPositionStrategy](https://basescan.org/address/0xB5552F5a08a18bF3f7938f53026EC9DC87eac294#code): multi-position harvest and multi-position compound (`harvest`, `compound`, `compoundFor`, including routing rewards from several positions into one destination).
- [FarmBatchStrategy](https://basescan.org/address/0xa8fc9411C3c2CD807C73c2C5eBDF82A7A9dAc8D4#code) and [ExitBatchStrategy](https://basescan.org/address/0xcaB15f254Da18Cac0dD468d7678c188e2CD0Cc66#code): owner batch operations (`deposit`, `increase`, `exit`, `rebalance`) and single-transaction batch exit across positions on a chain.
- [BridgeDepositStrategy](https://basescan.org/address/0xcA855dDb1CFb20ea1d035DB7c81C0A5B6881D00B#code) and [BridgeWithdrawStrategy](https://basescan.org/address/0x65EbDbd053F6aF62F7c9D78d498bE4acF73A72c7#code) (plus `EkuboBridgeStrategy` and `BinBridgeStrategy`): cross-chain deposits from another chain into a destination farm and cross-chain withdrawals.
- [SweepStrategy](https://basescan.org/address/0x74a1436752f397a70d5642CE189052aE681D2418#code): recovers ERC20 (`sweepTokens`), ERC721 (`sweepErc721`), or ERC1155 (`sweepErc1155`) tokens left in or accidentally sent to your Sickle.

### Automation, Settings Registries, and GasAccount

[Automation](https://basescan.org/address/0x6e0B070ddD8f92E62f46dfaF76354FAe6932C0F3#code) executes automated actions on a Sickle only when the owner has enabled automation on that chain (and granted per-action consent on consent-aware deployments) and saved per-position rules.

Per-position rules are stored on-chain in [PositionSettingsRegistry](https://basescan.org/address/0x92abe974Ac8fb77f87306714966Fb91cFf4e39e2#code) for fungible LP positions and [NftSettingsRegistry](https://basescan.org/address/0xa337F9Db2313B4951F8a5dA7a29698b81398a24c#code) for concentrated-liquidity positions (with matching registries for Bin and Ekubo positions).

[GasAccount](https://basescan.org/address/0x2961932c1d3177d15e09075D0B8D8ee7Ab242c71#code) is a standalone per-chain contract holding optional prepaid gas balances, per-operation fee caps, and minimum charge intervals. Because it lives outside individual Sickle clones, existing users opt in without deploying a new Sickle or migrating positions; see [Prepaid Gas Account](automation/gas-account.md).

Published security reviews for Sickle and its strategy contracts are listed in [Audits](audits.md).
