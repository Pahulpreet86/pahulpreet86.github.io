---
layout: post
title:  "Overview of Blockchain Technology"
author: Pahulpreet Singh Kohli
categories: [Blockchain, Smart Contract] 
image: assets/images/heroes/overview-of-blockchain-technology.png
description: "The blockchain is an ordered data structure, which stores the blocks of transactions in back-linked list form.The blocks in the blockchain are linked back to their parent or previous block. Therefore, blockchain can be imagined as a vertical stack with the first block at the bottom and its child blocks forming layered structure one on top of the other with the youngest child at the top.The height of the stack will refer to the size of the blockchain."
comments: false
---

> **In short:** A blockchain is a chain of blocks in which each header carries its parent's hash and a Merkle root of its transactions, so changing any past transaction breaks every later link.

- Each block holds a header of metadata and a list of transactions.
- The block hash, computed from the header, identifies the block.
- The Merkle root in the header summarises every transaction, so the block hash depends on each one.
- Every header stores its parent's hash, which lets nodes verify new blocks and makes old transactions hard to alter.
- Smart contracts stored on the chain let transactions run reliably without a third party.

A **blockchain** is an ordered data structure that stores blocks of transactions as a back-linked list: every block links back to its parent, the previous block. Picture it as a vertical stack with the first block at the bottom and each child block layered on top of the one before it, the youngest at the top. The height of that stack is the size of the blockchain.

To see how the stack grows, we will follow one transaction. Suppose transaction A is broadcast to the network and collected into a new block.

## A block holds a header and a list of transactions

A **block** is the container in the blockchain data structure that stores transactions along with the status of each transaction. Generally a block is around 1mb in size.

**Fig. 1.** Simplified structure of the block


![image]({{ site.baseurl }}/assets/images/image3.png)

Reading the block from the top:

1. A block size field.
2. The header, which carries the block's metadata.
3. A transaction counter that records how many transactions the block contains.
4. The list of transactions, which varies in size.

Transaction A sits in that final list, and the counter counts it.

## The header carries three pieces of metadata

The header holds:

1. The previous block hash, which refers to the previous block in the blockchain.
2. The difficulty, timestamp and nonce, which are used to secure the system against any fraudulent transaction and in the mining process.
3. The Merkle tree root, a data structure used to summarise every transaction in the block efficiently.

**Fig. 2.** describes the structure of the block header.


![image]({{ site.baseurl }}/assets/images/image4.png)


Transaction A does not appear in the header directly. It reaches the header only through the Merkle root, which we build below.

## The block hash identifies the block

The block hash is the main identifier for a block in the blockchain. We compute it by running the SHA256 cryptographic hash algorithm over the block header; the 32-byte result is the block hash. Because the header contains the Merkle root, and the Merkle root depends on transaction A, changing A changes the block hash.

The hash is neither stored on the node's storage nor included in the block's data structure. Instead, the block's metadata stores a database table containing block hash values for faster retrieval and indexing. Each node of the network computes the hash itself as it receives the block.

## The Merkle root summarises every transaction

A **Merkle tree** is a binary tree data structure used to summarise all the transactions in a block efficiently. We build it by hashing pairs of nodes repeatedly until only one hash is left, the root node. With n transactions to summarise, the time complexity to search for any transaction in a Merkle tree is O(2\*log2(N)), which is very efficient.

The tree is built bottom-up. Suppose our block holds just two transactions, A and B:

1. A and B form the leaf nodes.
2. We hash each with the SHA256 cryptographic hash algorithm, producing a 32-byte hash value for each.
3. To summarise the pair in their parent node, we concatenate the two 32-byte values into a 64-byte value.
4. We double-hash that to produce the parent's 32-byte hash value.

**Fig. 3.** Merkle tree structure

![image]({{ site.baseurl }}/assets/images/image1.png)


That 32-byte value is what the block header stores. Because a Merkle tree is a binary tree, it needs an even number of transactions; if there is an odd number to summarise, the last transaction's hash value is copied so the number of leaf nodes becomes even. Had our block held A, B and a third transaction C, C's hash would be paired with a copy of itself.

## Each block links to its parent's hash

Each block has a hash value generated from its header, and each header has a previous hash field that refers to the hash value of its parent. So once the block holding transaction A is hashed, the next block to be assembled writes that hash into its own previous hash field. This sequence of hashes connects every block to its parent, all the way back to the first block, and that chain of blocks is the blockchain.

**Fig. 4.** Blockchain


![image]({{ site.baseurl }}/assets/images/image5.png)

{% include diagram.html name="blockchain-link" caption="Figure 5. Each header carries the previous block's hash, so editing one transaction breaks every later link." %}


Every node in the network maintains a local copy of the blockchain, starting from the first block, the genesis block. When a node receives a block from the network, it verifies the block before adding it to its existing chain:

1. The node examines the previous hash field of the new block's header.
2. If following that field leads back through the chain to the hash of the genesis block, the node adds the new block, because it is a child of the same genesis block.

This is also why transaction A is hard to alter after the fact: a changed A gives a changed Merkle root, a changed block hash, and a previous hash field in the next block that no longer matches.

## Smart contracts remove the third party

The second generation of blockchain made transactions reliable without a third party with the help of user-defined scripts known as **smart contracts**. A smart contract is a user-defined, partial or self-executing script that states and enforces a contractual agreement. It helps with verification and allows the transaction between the blocks to occur.

Suppose transaction A was released by such a script once the agreed conditions were met. The script itself is stored in the blockchain, so it is irreversible and traceable by every node in the network. Because the blockchain is decentralised, no node in the network can tamper with or control the contract, and that is what gives the transaction credibility without any third party involvement. When you look at a transaction on such a chain, you can check both the block that holds it and the contract that produced it.
