# Summary: Site Intelligence Agent for Business Location Planning

## Problem statement
The challenge is the explainability of decisions made for business site selection and billboard placements.

## Context
The project focuses on improving the reasoning behind site selection decisions, particularly for attracting specific demographics, such as young customers.

## Proposed approach
The approach involves using an agent to explain decision points based on scoring factors and context awareness, such as nearby points of interest (POIs).

## System architecture
The system uses a data foundation with open-source APIs like Overpass and Nominating for geocoding and POI retrieval. It includes a RAG implementation with semantic search using FAISS Vector Stores and a workflow agent called LangGraph.

## Key examples
A demo was presented analyzing a location in Bangalore for billboard targeting young crowds, using POIs like dining and cafes to score the location.

## Evaluation metrics
Not discussed.

## Failure modes and risks
The system's accuracy is limited by the availability of geo-related data and the need for a golden dataset for evaluation.

## Retrieval notes
The demo highlighted a mapping error due to limited geo-related data, emphasizing the need for comprehensive datasets.

## Source references
- Section title: Site Intelligence Agent for Business Location Planning
- Section time: 01:37:09–01:45:51
- Ticket ID: 012-site-intelligence-agent-for-business-location-planning
- Source URL: https://maven.com/p/321dc3