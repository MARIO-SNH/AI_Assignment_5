# AI Assignment

## Project Title
Implementation of AI Search Algorithms, AI-Based Travel Planner, Knowledge Graph, and Bayesian Network Inference

## Overview
This project contains four parts:

1. Minimax, Alpha-Beta Search, Heuristic Alpha-Beta Search, and Monte Carlo Tree Search
2. AI-Based Travel Planner
3. Knowledge Graph explanation and demo
4. Bayesian Network modeling and inference

---

# Part 1: Search Algorithms

## Problem Used
The search algorithms are implemented using Tic-Tac-Toe.

Tic-Tac-Toe is suitable because:
- It is a two-player adversarial game.
- It has clear terminal states.
- It allows comparison between optimal and heuristic search.
- It can be used to test Minimax, Alpha-Beta pruning, and MCTS.

## Algorithms Implemented

### Minimax Search
Minimax searches the full game tree.  
The maximizing player is X and the minimizing player is O.

Evaluation:
- X win = +1
- O win = -1
- Draw = 0

### Alpha-Beta Search
Alpha-Beta Search improves Minimax by pruning branches that cannot affect the final decision.

Alpha represents the best value for the maximizing player.
Beta represents the best value for the minimizing player.

### Heuristic Alpha-Beta Search
This version uses depth-limited search.  
When the depth limit is reached, a heuristic evaluation function estimates the board value.

The heuristic gives points for:
- Two Xs in a line
- One X in a line
- Center control
- Opponent threats

### Monte Carlo Tree Search
MCTS uses repeated random simulations to estimate the best move.

It has four phases:
1. Selection
2. Expansion
3. Simulation
4. Backpropagation

---

# Part 2: AI-Based Travel Planner

## Goal
The travel planner recommends a personalized day-wise trip plan based on:

- Destination
- Number of days
- Budget
- User interests

## Knowledge Base
The system uses a small hardcoded travel knowledge base containing:

- Tourist places
- Food recommendations
- Interest categories
- Estimated cost per day

## Example Input

Destination: Paris  
Days: 3  
Budget: 700  
Interests: romantic, food

## Example Output

Day 1: Eiffel Tower  
Day 2: Seine River Cruise  
Day 3: French Bakery  

Estimated Cost: $540  
Budget Status: Within budget

---

# Part 3: Knowledge Graph

## What is a Knowledge Graph?
A Knowledge Graph represents information as entities and relationships.

Example:

Paris --hasAttraction--> Eiffel Tower  
Paris --hasFood--> Croissant  

## Main Concepts
- Entity: A real-world object or concept
- Relationship: Connection between entities
- Triple: Subject, Predicate, Object
- Ontology: Formal structure of concepts and relationships
- RDF: Resource Description Framework
- SPARQL: Query language for RDF data

## Tools Used to Build Knowledge Graphs
- Neo4j
- Protégé
- Apache Jena
- RDFLib
- GraphDB

## Demo
The project includes a small RDFLib demo that creates a travel knowledge graph and queries attractions in Paris.

---

# Part 4: Bayesian Network

## What is a Bayesian Network?
A Bayesian Network is a probabilistic graphical model.  
It represents variables and conditional dependencies using a directed acyclic graph.

## Example Used
Rain → Traffic → Late

This means:
- Rain affects traffic.
- Traffic affects whether a person is late.

## Inference Question
What is the probability of being late if it is raining?

P(Late | Rain = Yes)

## Tool Used
The implementation uses pgmpy.

---

# How to Run

## Install requirements

```bash
pip install -r requirements.txt