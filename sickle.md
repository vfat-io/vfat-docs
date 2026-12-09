---
label: Sickle
order: 101
---

# Sickle

[Sickle](https://basescan.org/address/0xFfF75D099baeE29F447866bC5299Cd67C04761C8#code#F1#L1) is a smart contract wallet, deployed for each vfat.io user on each chain in order to manage their yield farming positions. It is similar to DSProxy.

It is deployed by the [SickleFactory](https://basescan.org/address/0x71D234A3e1dfC161cc1d081E6496e76627baAc31#code#F1#L1), the first time a user opens a position on a chain.

It has a [Multicall](https://basescan.org/address/0xFfF75D099baeE29F447866bC5299Cd67C04761C8#code#F3#L41) function which batches actions together such as swapping, adding liquidity, staking etc. This function is gated, it can only be called by strategies registered in [SickleRegistry](https://basescan.org/address/0x2Ef5EAFA8711E2441Bd519EED5d09F8DFEf2Ecf3#code#F1#L1), and it can only target contracts also registered in [SickleRegistry](https://basescan.org/address/0x2Ef5EAFA8711E2441Bd519EED5d09F8DFEf2Ecf3#code#F1#L33).

Strategies are multicall recipes. Their functions can either be called by anyone if they don't require a deployed Sickle (`deposit`) or only by Sickle owners (`withdraw`, `harvest`, `compound`, etc).

The core strategies deployed on Base include (addresses vary by chain and contract version):

[FarmStrategy](https://basescan.org/address/0xeae9d0c80ca626d2b0eb61B13d0c5d8F24ebFE3e#code) is the main strategy for fungible LP positions. Its functions include `deposit`, `increase`, and `withdraw` (swapping in any token onto a staked liquidity position, or swapping out to any token), `harvest` (claiming rewards and swapping them), `compound`, and `exit` (harvest + withdraw), as well as swap-free `simpleDeposit`, `simpleIncrease`, `simpleWithdraw`, `simpleHarvest`, and `simpleExit` functions for interacting directly with LP and reward tokens.

[NftFarmStrategy](https://basescan.org/address/0x3F881fe1496371b9FA0784CA37C1e3ABaE81234A#code) manages concentrated-liquidity (NFT) positions, supporting `deposit`, `increase`, `decrease`, `withdraw`, `harvest`, `compound`, `exit`, `rebalance`, and `move`, as well as swap-free `simpleDeposit`, `simpleWithdraw`, `simpleHarvest`, and `simpleExit` functions.

[SweepStrategy](https://basescan.org/address/0x74a1436752f397a70d5642CE189052aE681D2418#code) allows you to sweep ERC20 (`sweepTokens`), ERC721 (`sweepErc721`), or ERC1155 (`sweepErc1155`) tokens that have been left in your Sickle, or sent there by accident.
