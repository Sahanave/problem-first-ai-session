# Summary: Project 3: NutriOS - AI-Powered Nutrition Tracker

## Problem statement
Not discussed.

## Context
The presentation discusses the development of NutriOS, an AI-powered nutrition tracker and planner designed to simplify calorie tracking and provide recipe suggestions based on dietary goals and preferences.

## Proposed approach
The NutriOS app allows users to log food intake by taking images of their meals, which are then analyzed to estimate calorie content. It also provides recipe suggestions from YouTube based on remaining calorie budgets and user preferences.

## System architecture
The system includes a Goals Database for storing calorie and macro goals, and a History Database for tracking food logs. It uses a Nutrition Extraction LLM for processing inputs and a model router to optimize cost and latency. An autonomous agent performs YouTube searches for recipe suggestions.

## Key examples
- Users can log meals by taking pictures or entering descriptions, which are processed to estimate calories and macros.
- The app suggests YouTube recipes based on remaining calorie budgets and user preferences, filtering out unwanted ingredients.

## Evaluation metrics
Evaluation metrics include LLM token usage, latency, and accuracy of calorie estimation.

## Failure modes and risks
Risks include potential hallucinations in recipe suggestions, which are mitigated by using RAG (Retrieval-Augmented Generation) to focus on relevant YouTube recipes.

## Retrieval notes
The presentation includes a live demo and discusses three iterations of the project, focusing on optimizing model selection and integrating user preferences.

## Source references
- Section title: Project 3: NutriOS - AI-Powered Nutrition Tracker
- Section time: 00:33:01–00:42:43
- Ticket ID: 005-project-3-nutrios-ai-powered-nutrition-tracker
- Source URL: https://maven.com/p/23a1a8/2-designing-agentic-ai-systems-for-enterprise-use-cases