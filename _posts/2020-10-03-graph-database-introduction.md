---
layout: post
title:  "Introduction to Graph Database"
author: Pahulpreet Singh Kohli
categories: [Graph Database, Data Management, Triple Stores, RDF, Resource Description Framework, Property Graph, Hypergraph] 
image: assets/images/heroes/graph-database-introduction.png
description: "Graph Database are increasingly being adopted in various industries, such as healthcare, retail, financial services, given their ability to represent data from the real world and help to analyse various data relationships. Graph Database is a NoSQL database which uses nodes to store data entities, and edges to store relationships between the entities."
comments: false
---

> **In short:** A **graph database** is a NoSQL database that uses nodes to store data entities and edges to store the relationships between those entities. Property graphs, triple stores and hypergraphs differ in how they model those relationships, so the right one depends on what your relationships need to carry.

- Industries adopt graph databases to model real-world entities and analyse how they relate.
- Property graphs put properties on nodes and relationships and support index free adjacency.
- Triple stores hold data as subject-predicate-object triples and traverse through an index.
- Hypergraphs let one hyperedge join any number of nodes, which suits many to many relationships.
- Graph databases query relationships quickly and flexibly, but lack a standard query language and are difficult to scale.

## Graph databases model data as connected entities

Graph databases are increasingly adopted in industries such as healthcare, retail and financial services, because they represent data the way it occurs in the real world and help analyse the relationships within it.

To compare the kinds of graph database, we hold one tiny graph fixed. Suppose two people, Asha and Ravi, both work at a company called Acme: three entities and two "works at" relationships.

{% include diagram.html name="graph-models" caption="Figure 1. The same fact in a property graph, a triple store and a hypergraph." %}

## Property graphs carry properties on nodes and relationships

A property graph lets us assign properties to the entities, to their relationships, or to both. Databases built on it also support index free adjacency: we can traverse from Asha to Acme without needing an index.

![](https://lh5.googleusercontent.com/rN1n3-Zj_pDKrzOzFuWMwUrP3NgaGqvE_tNJWb0Hz3yIXW2TRhuVOKIM1605nwBPZYQyqMiAB0zzyNZOfJzYBbrtr1vh2NbQhOUE2Wp3d9b62rzThifn3AAUBVVU5ZUT6xQPfyXD)

In a property graph:

- **Nodes** represent the entities or objects in the graph. Asha, Ravi and Acme are each a node. A node can contain properties as key-value pairs, such as `name: Asha`, and be labeled with one or more labels, such as `Person`.

- **Relationships** represent the named relationships between different entities. `WORKS_AT` is one. A relationship can also contain properties, such as `since: 2018`, and is directional, with a definite start node (Asha) and end node (Acme).

Property graph based database services:

- [Neo4j](https://neo4j.com/)
- [AWS Neptune](https://aws.amazon.com/neptune/)

## Triple stores link subject-predicate-object triples

A triple store, or RDF (Resource Description Framework) database, stores data as triples in a subject-predicate-object structure. Our graph becomes two triples: (Asha, worksAt, Acme) and (Ravi, worksAt, Acme). The data is logically linked, so Acme is the same resource in both.

![](https://lh5.googleusercontent.com/m4ymdIyFModi1-oO_ixqfgTo4nS5wLElzFs9bLlGqDIurcjGoxNgNQpg6--ZJ4Gl6q5X7N3aSMAjb8TQZNd2JjI7EO-VKi_dVMXNGUogpF2L6Gc0VxEPLuM_KeGrU2tY6GplkBsd)

Triple stores do not support index free adjacency, so getting from Asha to Acme goes through an index.

Triple Stores / RDF based database services:

- [AllegroGraph](https://franz.com/agraph/allegrograph/)
- [GraphDB](http://graphdb.ontotext.com/graphdb/)

## Hypergraphs join many nodes with one hyperedge

A hypergraph is useful for modelling many to many relationships. Its relationship is called a **hyperedge**, and a hyperedge allows any number of nodes at either end. Instead of two separate `WORKS_AT` edges, we draw one hyperedge with Asha and Ravi at one end and Acme at the other.

![](https://lh3.googleusercontent.com/mGTY3hCzvxC6q41Xwm_L0d15aGnPVWOK0TyFyj9wWKcjWacZmkOr8bGycgZirspjoW0pSAE-JHy7BHgvwKlW-Y1B4CdjckhIzoGeddf9obud7eKmlWhyaFkTB_VUDxvhr1vO4Rm6)

Hypergraphs are more generalizable and are multidimensional. Property graphs and hypergraphs are isomorphic, in that a property graph can be represented by a hypergraph, but the reverse is not possible.

Hypergraph based database services:

- [HyperGraphDB](http://www.hypergraphdb.org/)

## Graph databases trade portability and scale for fast, flexible queries

### Advantages of Graph Databases

- Query speed depends only on the number of concrete relationships involved, not on the total amount of data in the database. Finding where Asha works costs the same whether the database holds three nodes or millions.

- Real world data relationships and hierarchies are easy to represent.

- The representation is flexible and follows agile structures: entity and relationship definitions can be altered dynamically. We could add a `role` property to Asha's `WORKS_AT` without touching Ravi's.

### Disadvantages of Graph Databases

- Each provider specifies its own syntax or language for updates and queries, so there is no standard query language that works for every graph database. A query that finds Asha's employer in one product will not run unchanged in another.

- Graph databases are difficult to scale, because they are designed as a single-tier architecture.

## Pick the kind that matches your relationships

If your workload is about how records relate rather than how many exist, the graph model fits. Which kind you pick depends on whether you need:

- properties on the relationship itself (property graph)
- logically linked triples (triple store)
- one relationship joining many nodes (hypergraph)

### References

-   [https://www.itworldcanada.com/blog/a-quick-primer-on-graph-databases/434215](https://www.itworldcanada.com/blog/a-quick-primer-on-graph-databases/434215)

-   [https://www.bloorresearch.com/technology/graph-databases/](https://www.bloorresearch.com/technology/graph-databases/)

-   [https://www.eweek.com/database/why-experts-see-graph-databases-headed-to-mainstream-use](https://www.eweek.com/database/why-experts-see-graph-databases-headed-to-mainstream-use)

-   [https://whatis.techtarget.com/definition/graph-database](https://whatis.techtarget.com/definition/graph-database)

-   [https://neo4j.com/blog/other-graph-database-technologies/](https://neo4j.com/blog/other-graph-database-technologies/)

-   [https://towardsdatascience.com/graph-databases-whats-the-big-deal-ec310b1bc0ed](https://towardsdatascience.com/graph-databases-whats-the-big-deal-ec310b1bc0ed)

-   [https://simplea.com/Articles/what-is-a-graph-database](https://simplea.com/Articles/what-is-a-graph-database)

-   [https://neo4j.com/use-cases/](https://neo4j.com/use-cases/)
