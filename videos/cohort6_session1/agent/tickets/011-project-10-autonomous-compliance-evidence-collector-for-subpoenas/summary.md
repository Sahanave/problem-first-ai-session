# Summary: Project 10: Autonomous Compliance Evidence Collector for Subpoenas

## Problem statement
The challenge is to handle legal requests for customer data, such as subpoenas, while protecting customer privacy, especially given new privacy laws in states like California and Washington.

## Context
Companies face dual obligations to comply with legal data requests and protect customer privacy. Typically, a single paralegal with limited data literacy handles these requests, which can involve sensitive information about individuals.

## Proposed approach
The proposed solution is an AI-powered tool that analyzes subpoenas to assess privacy risks and provide recommendations to legal teams. It aims to balance compliance with privacy protection.

## System architecture
The system involves a workflow where subpoenas are decomposed and data is extracted from data lakes and warehouses. Locations are mapped and classified to generate a risk score, which informs the legal team's response.

## Key examples
A demo was shown using LangFlow, where a mock subpoena was processed to extract key information and generate a privacy risk report, including recommendations for compliance.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Not discussed.

## Retrieval notes
The presentation included a demo and a discussion of the system's iterations, focusing on enhancing determinism and autonomy in processing subpoenas.

## Source references
- Section title: Project 10: Autonomous Compliance Evidence Collector for Subpoenas
- Section time: 01:40:12–01:50:31
- Ticket ID: 011-project-10-autonomous-compliance-evidence-collector-for-subpoenas
- Source URL: https://maven.com/p/2b7917/1-designing-agentic-ai-systems-for-enterprise-use-cases