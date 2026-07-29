# Summary: AI-Powered Employee Access Management System

## Problem statement
Manual onboarding and offboarding of employees across multiple SaaS tools create administrative bottlenecks and security loopholes.

## Context
Large organizations use numerous SaaS tools, leading to complex and inefficient access management processes. This can result in security incidents and financial losses due to continued subscriptions for inactive users.

## Proposed approach
An AI tool that integrates with HR management systems to automate the onboarding and offboarding process, using a policy engine to determine access based on role and company policy documents.

## System architecture
The system involves an LLM-powered policy engine that integrates with HR systems. It uses a semi-autonomous approach with Tinyfish agents for provisioning, with human oversight for high-risk access controls. Future iterations aim for a fully autonomous system with threat intelligence auditing.

## Key examples
A demo was shown where the system automatically provisions low-risk tools and requires human approval for high-risk tools, maintaining an audit trail for security.

## Evaluation metrics
Not discussed.

## Failure modes and risks
Security is a primary concern, requiring compliance with standards like SOC 2, ISO, and GDPR. The system must ensure secure operations and maintain audit trails.

## Retrieval notes
The presentation included a live demo of the system's semi-manual implementation, showcasing the human-in-the-loop process for high-risk tools.

## Source references
- Section title: AI-Powered Employee Access Management System
- Section time: 01:19:14–01:27:34
- Ticket ID: 010-ai-powered-employee-access-management-system
- Source URL: https://maven.com/p/321dc3