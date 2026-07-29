# Summary: Digital Twins for AI-Native Enterprise Software

## Problem statement
Enterprise software is traditionally built with the assumption that humans are the primary data entry layer, leading to inefficiencies and limited decision-making assistance in the transaction layer.

## Context
Businesses often spend significant resources on integrating various tools for end-to-end processes, with sales representatives spending only a fraction of their time on actual selling activities. Current AI implementations in legacy systems face challenges in decision-making transparency and error tracing.

## Proposed approach
The approach involves creating a digital twin that autonomously performs enterprise tasks by learning from human interactions and decisions. This system ingests various forms of communication, proposes actions with confidence scores, and learns from human approvals or rejections.

## System architecture
The system includes modules such as Signals Queue for AI proposals, Learning for model performance, Rejections for training data, and Knowledge for understanding enterprise-specific contexts. It uses a small language model for cost-effective inference and maintains security by filtering data access based on roles.

## Key examples
- Proposals for CRM actions with confidence scores.
- Handling ambiguous terms like "ZB" by learning from context.
- Identifying individuals in communications based on co-occurrences.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Not discussed.

## Retrieval notes
The presentation included a demo of the platform, WatGen, showcasing its various modules and functionalities.

## Source references
- Section title: Digital Twins for AI-Native Enterprise Software
- Section time: 01:27:34–01:37:09
- Ticket ID: 011-digital-twins-for-ai-native-enterprise-software
- Source URL: https://maven.com/p/321dc3