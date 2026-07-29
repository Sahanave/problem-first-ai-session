# Summary: Mail Pilot: An AI Assistant for the Visually Impaired

## Problem statement
Loss of autonomy for visually impaired individuals, particularly in reading mail and paying invoices.

## Context
There are over 285 million visually impaired people globally, with 43 million being completely blind. This number is expected to increase as the population ages.

## Proposed approach
Develop an AI assistant to help visually impaired individuals manage mail, detect scams, and avoid duplicate uploads.

## System architecture
The system includes an initial onboarding process to gather user preferences, updates on mail forms, and scam detection. It uses Sonnet 4.6 for image extraction, pydantic for structured output, and Twilio for WhatsApp integration.

## Key examples
- Onboarding process to gather user information and preferences.
- Detection of duplicate mail uploads.
- Scam detection with alerts sent via preferred communication channels.

## Evaluation metrics
F2 score for evaluating scam detection effectiveness, prioritizing highlighting potential issues over missing them.

## Failure modes and risks
Potential hallucinations in LLM outputs, privacy concerns with personal information handling.

## Retrieval notes
The presentation included a demo and discussed the iterative development process, focusing on improving accuracy and integrating communication tools.

## Source references
- Section title: Mail Pilot: An AI Assistant for the Visually Impaired
- Section time: 02:02:54–02:11:08
- Ticket ID: 015-mail-pilot-an-ai-assistant-for-the-visually-impaired
- Source URL: https://maven.com/p/321dc3