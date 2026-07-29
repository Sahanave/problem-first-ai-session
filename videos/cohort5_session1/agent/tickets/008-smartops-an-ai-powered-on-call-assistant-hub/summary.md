# Summary: SmartOps: An AI-Powered On-Call Assistant Hub

## Problem statement
On-call support engineers face repetitive tasks and inefficiencies, spending over 15 hours per week on data gathering and correlation, leading to resolution lags and impacting SLAs and reputation.

## Context
The system is designed to address inefficiencies in incident management for on-call engineers, particularly during off-hours, by automating data correlation and providing actionable insights.

## Proposed approach
The SmartOps Assistant Hub is an AI-powered on-call assistant that integrates with existing tools like Datadog, Jira, and Slack. It aims to reduce downtime and improve incident resolution times through automated triage, recommendations, and supervised execution.

## System architecture
The system operates in three iterations:
1. Incident understanding through signal gathering and LLM-generated summaries.
2. Recommendation and guidance using past incident data and runbooks.
3. Supervised execution with risk-tier classification and controlled automation.

## Key examples
The demo showcased the system's ability to log incidents, perform fast triage, and provide quick recap analyses. It demonstrated the approval process for executing fixes and the use of AI assistance for context retrieval and summarization.

## Evaluation metrics
- Hallucination rate
- 70% acceptance and 85% classification accuracy in iteration two
- Zero critical incidents treated as routine in iteration three

## Failure modes and risks
The system includes guardrails to prevent risky behavior, such as RBAC, PII masking, confidence thresholds, identity-aware retrieval, and blast radius checks before execution.

## Retrieval notes
The presentation highlighted the iterative development of the system, focusing on maintaining human oversight and trust while enhancing automation capabilities.

## Source references
- Section title: SmartOps: An AI-Powered On-Call Assistant Hub
- Section time: 01:01:30–01:11:51
- Ticket ID: 008-smartops-an-ai-powered-on-call-assistant-hub
- Source URL: https://maven.com/p/321dc3