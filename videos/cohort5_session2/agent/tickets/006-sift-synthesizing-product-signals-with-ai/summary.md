# Summary: Sift: Synthesizing Product Signals with AI

## Problem statement

Product managers face challenges in synthesizing thousands of signals from various sources to determine what to build in a product. This process is time-consuming and takes weeks, detracting from their ability to build effective products.

## Context

Product managers and leaders need to prioritize product development based on signals from customer calls, feature requests, competitive and market intelligence, and other sources. These signals are often stored in disparate systems, making synthesis difficult.

## Proposed approach

The proposed solution is to help product managers synthesize signals in real-time using a dashboard that classifies signals into themes. This involves using AI to automatically classify and rank these signals based on factors like revenue impact, competitive differentiation, and feasibility.

## System architecture

The system uses a vector database to store inputs such as Gong transcripts and feature requests. It combines internal customer signals with external market research and competitive analysis to rank themes and prioritize product development.

## Key examples

A dashboard is presented as a future state where product managers can see synthesized themes and drill down into supporting evidence. The system uses dummy data from Descript, an AI technology, to demonstrate the classification of signals into themes.

## Evaluation metrics

Evaluation focused on data fairness, ensuring no bias by rule compliance, and source validation. In the second iteration, guardrails were introduced to ensure market research mapped to top themes, with validation of faithfulness.

## Failure modes and risks

Not discussed.

## Retrieval notes

The presentation included a demo and was divided into three iterations, each building on the previous one to improve the synthesis and ranking of product signals.

## Source references

- Section title: Sift: Synthesizing Product Signals with AI
- Section time: 00:52:33–01:01:42
- Ticket ID: 006-sift-synthesizing-product-signals-with-ai
- Source URL: https://maven.com/p/d13023