# Summary: Project 4: Hard Pass - AI for Startup Pitch Practice

## Problem statement
Founders often practice their startup pitches with people who are too supportive, which does not prepare them for critical investor feedback.

## Context
The project is designed to provide startup founders with critical feedback on their pitches before they present to investors. The system uses AI to simulate critical personas that challenge the founders' ideas.

## Proposed approach
The approach involves creating an AI system that simulates three critical personas: a YC partner, a target customer, and a failed founder. These personas provide adversarial feedback to help founders refine their pitches.

## System architecture
- The system uses a frontend with Supabase for session management.
- Moss is used as an on-device memory layer to warm up with relevant data.
- LiveKit Cloud is used for real-time voice interaction, employing DeepGran for speech-to-text and text-to-speech.
- Gemini 2.5 Flash is used to ensure low latency.
- The system includes a moderator to orchestrate the sequence of interactions between the founder and the AI critics.

## Key examples
- The system provides verdicts such as hard pass, soft pass, or green light based on the pitch quality.
- Example feedback includes questions like "Why would we trust you versus Craigslist?" with suggestions for better responses.

## Evaluation metrics
- Question quality is evaluated by an AI judge.
- Human evaluation checks if the AI's feedback aligns with human judgment.
- Automated cross-session adaptation and code-based session integrity are also evaluated.

## Failure modes and risks
Not discussed.

## Retrieval notes
The demo faced connectivity issues during the presentation, but past session examples were shown.

## Source references
- Section title: Project 4: Hard Pass - AI for Startup Pitch Practice
- Section time: 00:42:43–00:52:24
- Ticket ID: 006-project-4-hard-pass-ai-for-startup-pitch-practice
- Source URL: https://maven.com/p/23a1a8/2-designing-agentic-ai-systems-for-enterprise-use-cases