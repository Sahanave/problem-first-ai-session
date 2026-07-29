# Summary: Project 4: Customer Escalation Resolution Copilot

## Problem statement
The problem is that support engineers spend significant time manually gathering context from various sources like Confluence, Jira, internal docs, chat, and logs for customer escalations, which are beyond self-service capabilities.

## Context
The project is designed for support engineers who handle high-stake tickets that require manual intervention. The goal is to reduce the time spent on triaging tickets while ensuring confidence in the process.

## Proposed approach
The approach involves creating a system that automates the retrieval and synthesis of information needed for ticket resolution, with a focus on evidence-based outputs to build trust and ensure auditability.

## System architecture
The system is developed in three iterations:
1. **Iteration 1**: Focuses on evidence retrieval using deterministic code and embedding models to create a structured JSON evidence pack.
2. **Iteration 2**: Introduces a reasoning model to synthesize information, with a focus on reducing unsupported claim rates.
3. **Iteration 3**: Adds a classifier control layer to route tickets based on severity and confidence levels.

## Key examples
The demo showcased scenarios with high-confidence and low-confidence ticket resolutions, illustrating the system's ability to retrieve and synthesize relevant information and provide evidence for human review.

## Evaluation metrics
- Retrieval accuracy: How often the correct tickets appear in the top five or ten results.
- Unsupported claim rate: Frequency of claims that cannot be backed up by evidence.
- Engineer interaction: Frequency of acceptance, editing, or rejection of AI outputs by engineers.

## Failure modes and risks
Not discussed.

## Retrieval notes
The system retrieves information from a database and external sources like StackOverflow when confidence is low, providing evidence for human review.

## Source references
- Section title: Project 4: Customer Escalation Resolution Copilot
- Section time: 00:44:50–00:54:55
- Ticket ID: 005-project-4-customer-escalation-resolution-copilot
- Source URL: https://maven.com/p/2b7917/1-designing-agentic-ai-systems-for-enterprise-use-cases