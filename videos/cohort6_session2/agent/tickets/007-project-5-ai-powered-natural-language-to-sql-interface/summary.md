# Summary: Project 5: AI-Powered Natural Language to SQL Interface

## Problem statement
The problem is that non-technical users, like Joe who maintains an e-portfolio of assets, face delays in obtaining answers to simple database queries, such as identifying which assets are overdue for maintenance. Currently, this process involves opening a ticket and waiting over two days for a response from database experts.

## Context
The project is part of a capstone initiative aimed at creating an AI-powered query interface for enterprise asset management databases. The goal is to streamline the process of querying databases, making it faster and more accessible for non-technical users while maintaining security and efficiency.

## Proposed approach
The approach involves replacing the legacy workflow, which has a two-day wait time, with an AI-driven workflow that provides instant responses. The system is designed to reduce the number of tickets raised and save costs for the company. It includes quality benchmarks and security measures integrated into a continuous integration pipeline.

## System architecture
The system architecture includes a dual-loop design for handling queries of varying complexity. It uses a hybrid search combining B25 keyword search and semantic meaning search to retrieve relevant schemas. The architecture incorporates guardrails for input and output security, and it uses Arize for observability, OpenTelemetry for monitoring, and CostTracker for cost management.

## Key examples
- The system can quickly answer complex queries, such as average CPU usage per host, which would be challenging even for seasoned database architects.
- It demonstrates the ability to block SQL injection attempts and irrelevant queries through predefined guardrails.

## Evaluation metrics
Quality benchmarks and evaluation metrics were established with the help of database experts and integrated into the continuous integration pipeline to ensure the system meets safety and performance standards.

## Failure modes and risks
Not discussed.

## Retrieval notes
The presentation included a live demo showcasing the system's ability to handle queries and enforce security measures effectively.

## Source references
- Section title: Project 5: AI-Powered Natural Language to SQL Interface
- Section time: 00:52:24–01:01:29
- Ticket ID: 007-project-5-ai-powered-natural-language-to-sql-interface
- Source URL: https://maven.com/p/23a1a8/2-designing-agentic-ai-systems-for-enterprise-use-cases