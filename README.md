## Overview

This repository contains my hands-on exploration of Google’s Agent Development Kit (ADK), focusing on how agent-based systems can be designed, orchestrated and extended for real-world Generative AI use cases.
The goal of this project is not just to experiment with LLMs but to understand how multi-agent systems can be engineered with clear responsibilities, workflows, tools and production considerations.

## Objectives

Understand the core concepts of Google ADK
Design and implement autonomous agents with specific goals
Explore tool integration and agent orchestration patterns
Learn how ADK supports scalable, production-ready AI systems
Build a foundation for extending this work using A2A and Vertex AI

## Key Concepts Covered : 

1. Agents
  - Self-contained execution units designed to achieve specific objectives
  - Capable of collaborating with other agents in a coordinated system
  - Can handle tasks ranging from simple queries to multi-step workflows

2. Tools
Agents can invoke real, executable capabilities such as:
  - Web or database search
  - Code execution
  - External APIs
  - OpenAPI-defined services

3. Session, State & Memory
  - ADK manages context through layered tracking:
  - Session: Current interaction thread
  - State: Dynamic data within the session
  - Memory: Long-term knowledge that agents can search and recall

4. Workflow Patterns
  - Sequential execution
  - Parallel agent execution
  - Loop-based workflows
  - Custom orchestration logic
These patterns enable building specialized agents that collaborate, rather than relying on a single monolithic model.

5. Callbacks & Control
The implementation also explores ADK’s callback mechanisms, allowing hooks into:
  - Before/after agent execution
  - Before/after model invocation
  - Before/after tool execution
This provides greater control for observability, safety, auditing, and custom behavior.
