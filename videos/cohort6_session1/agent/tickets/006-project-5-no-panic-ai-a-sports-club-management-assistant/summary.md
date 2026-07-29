# Summary: Project 5: No Panic AI - A Sports Club Management Assistant

## Problem statement
Alan, the owner of a sports club, spends 80% of his time on mundane tasks, responding to questions from coaches, players, and parents, which prevents him from doing what he enjoys.

## Context
Alan uses a Discord channel named "Alan's Bot" to manage inquiries, but it is not an actual bot. The need for an AI solution arises from the high volume of repetitive and time-consuming interactions.

## Proposed approach
The proposed solution is an AI-powered assistant to handle inquiries and manage scheduling tasks. The system uses a combination of machine learning and caching to provide quick and accurate responses.

## System architecture
The system includes a webpage interface with prompts that interact with a machine learning model. It uses caching for repeated questions and integrates with a web search limited to the nopanicvolleyball.com webpage. The system also handles scheduling data from Excel sheets using a tool that retrieves and processes this information.

## Key examples
- The AI assistant can provide session schedules for specific teams, such as the "14-1 boys," and remember context for follow-up queries.
- It uses BM25 and semantic search to handle keyword-specific queries and expand user questions for better information retrieval.

## Evaluation metrics
Metrics were designed in iteration one and measured in iteration two, showing improvements in token usage, cost, and latency, with up to 90% improvement in token usage and 96% in latency.

## Failure modes and risks
Challenges included handling PDFs with different fonts and formatting, which affected vector creation and answer reliability. Another issue was the AI's hallucination regarding a finance director's title, which required deep investigation to resolve.

## Retrieval notes
The system includes a self-critic fact check to provide disclaimers when unsure about answers, helping to build user trust.

## Source references
- Section title: Project 5: No Panic AI - A Sports Club Management Assistant
- Section time: 00:54:55–01:04:10
- Ticket ID: 006-project-5-no-panic-ai-a-sports-club-management-assistant
- Source URL: https://maven.com/p/2b7917/1-designing-agentic-ai-systems-for-enterprise-use-cases