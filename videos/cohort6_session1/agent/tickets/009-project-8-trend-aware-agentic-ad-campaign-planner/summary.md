# Summary: Project 8: Trend-Aware Agentic Ad Campaign Planner

## Problem statement
Not discussed.

## Context
The project addresses the complexities of retail media planning, where retailers like Target and Walmart need to convert campaign briefs from brands into actionable media plans. This involves decisions on ad placements, budget constraints, and trend signals.

## Proposed approach
The proposal involves developing an agentic AI system to support media planners by automating and optimizing the planning process. The system aims to reduce planning time from months to hours while ensuring plans are structured, consistent, and explainable.

## System architecture
The system evolves through three iterations:
1. **Iteration 1**: A workflow agent with two flows for creating initial plans and handling planner feedback. It uses a structured JSON, vector DB retrieval, and a deterministic optimizer for budget allocation.
2. **Iteration 2**: Introduces an autonomous agent for trend-aware guidance, allowing the system to incorporate current market trends and reason about their relevance.
3. **Iteration 3**: A multi-agent architecture with a router-based orchestrator comprising five agents: budget planning, trend analysis, creative generation, compliance guardrails, and narration. These agents maintain a shared campaign state and ensure cross-agent consistency.

## Key examples
Not discussed.

## Evaluation metrics
Evaluation includes:
- Router agents for accurate routing.
- LLM as a judge for trend relevance.
- Compliance agent for violation recall and false positive rate.
- Monitoring for deadlock and loop frequency.
- Performance improvement through time reduction in media planning.

## Failure modes and risks
Not discussed.

## Retrieval notes
The presentation did not include a demo but focused on the conceptual proposal of the solution.

## Source references
- Section title: Project 8: Trend-Aware Agentic Ad Campaign Planner
- Section time: 01:24:38–01:33:06
- Ticket ID: 009-project-8-trend-aware-agentic-ad-campaign-planner
- Source URL: https://maven.com/p/2b7917/1-designing-agentic-ai-systems-for-enterprise-use-cases