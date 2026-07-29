# Summary: First Check: An AI-Powered Pediatric Symptom Triage

## Problem statement
Parents often face uncertainty when their child falls ill during late hours, leading to unnecessary ER visits due to lack of guidance.

## Context
70% of pediatric ER visits are non-urgent, costing families thousands annually. Parents often seek ER help not because they believe the situation is serious, but because they lack alternatives.

## Proposed approach
First Check aims to provide parents with triage guidance before contacting a doctor or visiting the ER, using an AI-powered system to offer reassurance and specific advice.

## System architecture
The system evolved through three iterations:
1. **Iteration 1**: A single-turn workflow agent using a well-crafted prompt to provide guidance.
2. **Iteration 2**: Added structured follow-up questions, a curated knowledge base of AAP guidelines, and a retrieval pipeline with query expansion and re-ranking.
3. **Iteration 3**: Introduced an autonomous agent that decides what to ask and when to act, incorporating a child profile, dosage reference, and ER finder tools.

## Key examples
- Iteration 1 provided generic advice like "Offer sips of water every 15 minutes."
- Iteration 2 offered specific, traceable advice such as the AAP rehydration protocol.
- Iteration 3 demonstrated adaptive questioning and specific dosage recommendations based on the child's profile.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Not discussed.

## Retrieval notes
The system uses a retrieval pipeline that automatically grounds responses in guidelines, ensuring traceability and accuracy.

## Source references
- Section title: First Check: An AI-Powered Pediatric Symptom Triage
- Section time: 01:45:51–01:53:30
- Ticket ID: 013-first-check-an-ai-powered-pediatric-symptom-triage
- Source URL: https://maven.com/p/321dc3