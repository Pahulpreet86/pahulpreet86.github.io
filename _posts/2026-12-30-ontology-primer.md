---
layout: post
title: "Ontology Primer: What It Is, How It Is Defined and Where It Lives"
author: Pahulpreet Singh Kohli
categories: [Engineering, Ontology, Knowledge Graphs, Data Governance]
description: "An ontology is a formal, shared model of what a domain's data means. How it differs from a knowledge graph, the languages used to define it (RDF, RDFS, OWL, SKOS, SHACL), where it lives in an RDF store versus a property graph, and who uses one."
image: assets/images/heroes/ontology-primer.png
comments: false
---

> **In short:** An ontology is a formal, shared model of a domain: the kinds of things in it, how they relate and the rules that hold. A database schema says how one system stores data; an ontology says what the data means, so many systems, teams and AI models can share it.

- An ontology is built from five blocks: classes, relationships, properties, individuals and rules.
- An ontology, a knowledge graph and a graph database sit at different layers: meaning, meaning plus data, and storage technology.
- Teams usually combine several standards to define one: RDF as the data model, RDFS or OWL for meaning, SKOS for vocabularies and SHACL for validation.
- In an RDF store the ontology lives inside the data; in a property graph it lives outside, and the graph follows it.
- It gives every system one definition to map to, at the cost of modelling effort, skills and ongoing governance.

## An ontology is built from five blocks

“Formal” means software can read it, check data against it and reason with it, not only people. In asset management, for example, Client and Mandate are classes, *held by client* links them, and *a mandate is held by exactly one client* is a rule.

| Building block | What it is | Example |
|---|---|---|
| **Class** | A kind of thing, arranged in a hierarchy | Client; Pension Plan Client is a kind of Client |
| **Relationship** | A link between two classes | Mandate held by Client |
| **Property** | A value on a thing, with a datatype | Mandate has assets under management (decimal) |
| **Individual** | A real instance of a class | Mandate M-1042 held by Lakeside Pension Fund |
| **Rule (axiom)** | What must or cannot be true | Every Mandate is held by exactly one Client |

## Ontology, knowledge graph and graph database are different layers

The ontology is the meaning, a knowledge graph is meaning plus data, and property graphs and RDF stores are two ways to store that graph.

{% include diagram.html name="ontology-layers" caption="Figure 1. Meaning, then data, then storage technology. Entity resolution turns a knowledge graph into an entity knowledge graph." %}

| Term | What it is | Holds data? | Example |
|---|---|---|---|
| **Ontology layer** | The model of meaning: classes, relationships, rules, synonyms. Defines what can exist, not the records. | No, definitions only | “A Mandate is held by exactly one Client”; FIBO; schema.org |
| **Knowledge graph** | Real-world facts connected as a graph and described by an ontology: ontology + data | Yes | Google Knowledge Graph: Taj Mahal is located in Agra |
| **Entity knowledge graph** | A knowledge graph of resolved entities: each real person, company or product is one node, merged from all its records | Yes | Lakeside Pension Fund as one node, merged from CRM and transfer-agent records |
| **Property graph** | Storage and query model: nodes and edges carrying properties; no built-in meaning | Yes (implementation) | Neo4j, ArcadeDB, TigerGraph |
| **RDF / RDFS store** | Storage model where data and schema are both triples; RDFS/OWL definitions live inside it | Yes (implementation) | GraphDB, Stardog, Apache Jena |

Three distinctions do most of the work:

- An ontology is the schema of meaning; a knowledge graph is that meaning applied to data.
- A knowledge graph is a concept, while property graphs and RDF stores are technologies; the same knowledge graph can be built in either.
- An entity knowledge graph differs from a plain knowledge graph by entity resolution: merging the records that describe the same real thing into one node.

For how the ontology layer relates to the semantic and context layers that AI agents depend on, see [Context Layer, Semantic Layer, Ontology]({% post_url 2026-12-16-context-layer-semantic-layer-ontology %}).

## Teams combine several standards to define an ontology

Most ontologies are written in W3C (World Wide Web Consortium) standards; OMG (Object Management Group) and ISO add modelling and logic standards. Each has a different role, and a typical stack uses RDF as the data model, RDFS or OWL for meaning, SKOS for vocabularies and SHACL for validation.

| Language (body) | Role | What it expresses | Typical use | Considerations |
|---|---|---|---|---|
| **RDF**, Resource Description Framework (W3C) | Data model | Facts as subject → predicate → object triples; every thing named by a URI | Exchanging and merging data; written as Turtle or JSON-LD; base for RDFS and OWL | Data on a relationship needs RDF-star or an extra node |
| **RDFS**, RDF Schema (W3C) | Schema | Classes, subclasses, properties, domain and range | Simple hierarchies and typed relationships | No cardinality or disjointness |
| **OWL 2**, Web Ontology Language (W3C) | Ontology | Cardinality, disjoint classes, inverse and transitive properties | Formal domain models; industry ontologies such as FIBO; automated inference | Open world: a missing fact is unknown, not an error; reasoning cost grows with data |
| **SKOS**, Simple Knowledge Organization System (W3C) | Vocabulary | Labels, synonyms, broader/narrower terms, links between vocabularies | Taxonomies, code lists, synonym lists | Concepts are not classes; no logic |
| **SHACL**, Shapes Constraint Language (W3C) | Validation | Rules data must meet (closed world) | Data-quality checks with readable reports | Checks only; no inference |
| **ODM / UML** (OMG) | Modelling notation | Ontologies as UML-style diagrams, mapped to OWL | Design and documentation with software teams | Not every OWL feature maps to UML |
| **Common Logic** (ISO/IEC 24707) | Logic | Full first-order logic | Rules beyond OWL’s reach | Inference not guaranteed to terminate; specialist tools |

Property graphs (Neo4j, ArcadeDB, Amazon Neptune) are not on this list. They are a way to store and query data, not a language for defining meaning.

## An RDF store holds the ontology; a property graph follows one kept elsewhere

In an RDF store the ontology is part of the data: RDFS and OWL definitions are themselves triples, so data can be checked and reasoned over in place. A property graph's labels are names with no built-in meaning, so the ontology is defined elsewhere and the graph follows it. GQL graph types describe structure, not meaning.

Here is the same fact in both, *mandate M-1042 is held by Lakeside Pension Fund, since 3 March 2026*:

```turtle
# RDF + RDFS
:M1042 a am:Mandate ; am:heldByClient :Lakeside .
am:heldByClient rdfs:range am:Client .
```

```cypher
// Property graph
(:Mandate {id:'M-1042'})-[:HELD_BY_CLIENT {since:'2026-03-03'}]->(:Client {name:'Lakeside'})
```

| | RDF / RDFS store | Property graph |
|---|---|---|
| **Where the ontology is defined** | In the store, as RDFS/OWL triples | Outside the database; the graph follows it |
| **Identifiers** | Global URIs, shared across datasets | IDs local to one database |
| **Data on a relationship** | Extra triples or RDF-star | Properties on the relationship |
| **Query and validation** | SPARQL; SHACL | Cypher or GQL (ISO); database constraints |
| **Typical use** | Integrating sources, shared vocabularies, standards | Traversal, analytics, application back ends |

For the storage models themselves, see the [introduction to graph databases]({% post_url 2020-10-03-graph-database-introduction %}).

## An ontology gives one shared definition, and it costs modelling and governance

What it provides:

- One shared definition of terms across systems, teams and reports.
- A single target for mapping each data source once.
- Links to industry standards (FIBO for finance, schema.org for the web).
- Validation, inference and traceable answers.
- Context for search and AI: synonyms, related concepts, entity matching.

What it requires:

- Modelling effort and people with ontology skills.
- Governance as the business and its terms change.
- Agreement between teams on definitions.
- Mapping existing data onto the model.
- Tooling choices, since rich OWL reasoning on very large data is costly.

## Large platforms put an ontology, taxonomy or knowledge graph at the centre

These companies describe ontologies, taxonomies or knowledge graphs at the heart of their systems in their own engineering articles:

| Company | What they use it for | Approach | Article |
|---|---|---|---|
| **Netflix** | Unified Data Architecture: model content domains once and map them to every data store; business users browse concepts through a taxonomy | “Upper” metamodel on W3C RDF and SHACL | [Netflix Tech Blog](https://netflixtechblog.com/uda-unified-data-architecture-6a6aee261d8d) · [InfoQ](https://www.infoq.com/news/2025/12/netflix-upper-uda-architecture) |
| **Google** | Knowledge Graph behind Search: “things, not strings”; 500 million objects and 3.5 billion facts at launch | Entity knowledge graph | [Google blog](https://blog.google/products/search/introducing-knowledge-graph-things-not/) |
| **Amazon** | Product knowledge graph; AutoKnow grows it from the product taxonomy, user logs and catalogue | Taxonomy + knowledge graph | [Amazon Science](https://www.amazon.science/blog/building-product-graphs-automatically) |
| **LinkedIn** | Skills taxonomy that powers the Skills Graph for matching, recommendations and search | Taxonomy + graph | [LinkedIn Engineering](https://www.linkedin.com/blog/engineering/data/building-maintaining-the-skills-taxonomy-that-powers-linkedins-skills-graph) |
| **Airbnb** | Knowledge graph for categorisation and contextualisation, helping guests decide where to stay and what to do; built on a hierarchical taxonomy | Taxonomy + knowledge graph | [Airbnb Engineering](https://medium.com/airbnb-engineering/contextualizing-airbnb-by-building-knowledge-graph-b7077e268d5a) · [InfoQ](https://www.infoq.com/news/2019/03/wei-airbnb-knowledge-graph) |
| **Uber Eats** | Food ontology and knowledge graph to understand and expand search queries | Ontology + knowledge graph | [Uber Engineering](https://www.uber.com/blog/uber-eats-query-understanding/) |
| **BBC** | Domain ontologies as the basis of its Linked Data Platform for Sport, Education, Music and News | RDF / OWL linked data | [BBC ontologies](https://iptc.org/thirdparty/bbc-ontologies/) |
| **Palantir** | Foundry Ontology: a “digital twin of an organization” mapping datasets and models to objects, links and actions | Product ontology layer | [Palantir docs](https://palantir.com/docs/foundry/ontology/core-concepts/) |
