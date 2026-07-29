# Summary: Wealthwire AI: Autonomous Personal Wealth Management

## Problem statement
Most people lack a consolidated picture of their finances, with existing tools only categorizing data into tags without providing explanations or actionable insights.

## Context
The project addresses the need for a comprehensive financial management tool that not only categorizes financial data but also provides explanations and helps users achieve financial goals.

## Proposed approach
WealthWire AI allows users to upload financial statements and receive a categorized breakdown of spending, along with a plain language report. Users can ask follow-up questions in natural language, and the system adapts to user corrections over time.

## System architecture
The system was developed using a three-pronged iterative approach:
1. Deterministic pipeline for parsing documents and categorizing transactions.
2. Increased system agency with a chat agent and reduced token usage.
3. High agentic pipeline with SQL query generation and goal planning agent.

## Key examples
- Users can upload bank or investment statements to receive categorized spending breakdowns.
- The system allows for natural language queries and adjusts to user corrections.
- Specialized agents generate financial plans based on user-defined goals.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Accuracy is critical; hallucinated spending totals could lead to incorrect user actions. The system mitigates this by pre-computing aggregates locally.

## Retrieval notes
The presentation included a demo showcasing the system's capabilities, including transaction categorization and goal planning.

## Source references
- Section title: Wealthwire AI: Autonomous Personal Wealth Management
- Section time: 01:01:42–01:10:32
- Ticket ID: 007-wealthwire-ai-autonomous-personal-wealth-management
- Source URL: https://maven.com/p/d13023