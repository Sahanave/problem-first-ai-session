# Summary: Project 1: Atlas - AI Workforce Capacity Planner

## Problem statement
Many tech projects miss deadlines due to poor resource allocation, often relying on outdated methods like spreadsheets and Slack threads for planning.

## Context
Current tools like Jira and Workday are inadequate for effective workforce capacity planning, leading to inefficient project setups and replanning challenges.

## Proposed approach
Atlas aims to provide a solution by using AI to map team skills, capacity, costs, and projects to find the most efficient project paths and address staffing issues proactively.

## System architecture
The system is designed in three iterations:
1. A simple context-soft workflow planner using JSON data and LLM for staffing recommendations.
2. Incorporation of narrative context with RAG and structured data in a SQL database.
3. A real-time, memory-enabled replanning system for dynamic decision-making.

## Key examples
- Portfolio-level planning: Evaluates staffing capacity and risks based on current allocations.
- Project-level planning: Assesses staffing needs and constraints for new initiatives like a loyalty program.

## Evaluation metrics
The evaluation uses Arize with four metrics: relevance, specificity, gap label recall, and name recall.

## Failure modes and risks
Not discussed.

## Retrieval notes
The demo showcased the system's ability to provide low-cost, low-latency recommendations, but scaling to larger datasets requires more complex iterations.

## Source references
- Section title: Project 1: Atlas - AI Workforce Capacity Planner
- Section time: 00:14:39–00:23:34
- Ticket ID: 003-project-1-atlas-ai-workforce-capacity-planner
- Source URL: https://maven.com/p/23a1a8/2-designing-agentic-ai-systems-for-enterprise-use-cases