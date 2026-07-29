# Summary: Project 7: AI Change Impact Analyzer

## Problem statement
The challenge is identifying the impact of seemingly minor software changes, which can ripple across multiple services and applications, leading to significant issues.

## Context
Current tools like ServiceNow assist with broader change management but struggle with early identification of impacted areas. The team, having experienced these challenges, aimed to create a solution to address this gap.

## Proposed approach
The AI Change Impact Analyzer was developed to classify changes, gather evidence, reason over dependencies, estimate risk, and produce reports for engineers and management. The system was designed with guardrails to ensure it remains explainable, grounded, and safe for enterprise use.

## System architecture
The system evolved through three iterations:
1. A simple workflow classifier for change category identification and escalation.
2. An improved version using source code, dependency maps, and infrastructure artifacts for grounded analysis.
3. A bounded agent using intent routing, tool branches, retrieval memory, and human-in-the-loop verification to inspect evidence and reason through dependencies.

## Key examples
Not discussed.

## Evaluation metrics
The system was measured using metrics such as accuracy, groundedness, risk justification, and the ability to know when to ask for human help.

## Failure modes and risks
The system includes guardrails like human-in-the-loop, grounded retrieval, and bounded autonomy to mitigate risks and maintain control.

## Retrieval notes
The system uses a real open-source microservices repository, Graphify output, and local artifacts to ensure analysis is grounded in a realistic environment.

## Source references
- Section title: Project 7: AI Change Impact Analyzer
- Section time: 01:13:51–01:22:43
- Ticket ID: 010-project-7-ai-change-impact-analyzer
- Source URL: https://maven.com/p/23a1a8/2-designing-agentic-ai-systems-for-enterprise-use-cases