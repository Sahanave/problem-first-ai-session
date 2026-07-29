# Summary: Project 3: AI Procurement Intelligence Assistant for Logistics

## Problem statement
The current process of selecting third-party logistics partners is manual, opaque, and time-consuming, often taking four to six weeks and involving significant executive time. Incorrect selection can impair up to 30% of potential business profit.

## Context
The project focuses on e-commerce companies that rely heavily on third-party logistics firms for order fulfillment due to the significant capital required to build transportation infrastructure. The global market size for third-party logistics is about 1.3 trillion, with the US accounting for a third of that.

## Proposed approach
The team developed an AI system named VeRA to streamline the vendor selection process, aiming to reduce the time from several weeks to less than five hours. VeRA automates the generation of RFPs, normalizes vendor pricing, and provides cost comparisons to aid in decision-making.

## System architecture
VeRA uses a combination of large language models (LLMs) for tasks requiring interpretation, such as extracting pricing terms and summarizing research, and deterministic Python logic for tasks requiring accuracy, such as cost calculation and vendor ranking. The system is designed to be human-guided, with users reviewing outputs at each step.

## Key examples
An example provided involved VeRA identifying and flagging ambiguous pricing terms from a vendor's rate card, allowing the user to approve or correct mappings, which VeRA then stores for future use.

## Evaluation metrics
The goal is to reduce the vendor selection process from four to six weeks to less than five hours.

## Failure modes and risks
Not discussed.

## Retrieval notes
The presentation included a demo of the MVP, showcasing VeRA's dashboard and workflow, which involves requirement intake, RFP generation, vendor credibility checks, and cost simulation.

## Source references
- Section title: Project 3: AI Procurement Intelligence Assistant for Logistics
- Section time: 00:33:22–00:44:50
- Ticket ID: 004-project-3-ai-procurement-intelligence-assistant-for-logistics
- Source URL: https://maven.com/p/2b7917/1-designing-agentic-ai-systems-for-enterprise-use-cases