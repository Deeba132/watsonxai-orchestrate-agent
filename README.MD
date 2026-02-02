# 🤖 IBM Watsonx.ai Orchestrate Agent — Hackathon Project

This repository contains our submission for the **IBM AI Demystified Hackathon**, showcasing how we built AI agents in **Watsonx.ai Orchestrate** using **YAML tool definitions with open API**, **Python flow logic**, and **generative prompt nodes**.

---

## 🚀 Project Overview

We designed agents that automate workflows by chaining:

- **Tools** (defined by using openAPI configured via yaml)
- **Code blocks** (Python logic for data flow)
- **Generative prompts** (watsonx.ai foundation models for natural language output)

My contribution:

- Built **one complete agent** that integrates a custom tool (Search Google Patents via SerpApi 2), a Python flow node, and a generative prompt to summarize results.

Team contribution:

- Additional agents were built by teammates to extend functionality (3 more agents covering different tasks).

---

## 🧠 Workflow Diagram

```mermaid
flowchart TD
    A[User Input] --> B[openAPI Tool: Patent Search via SerpApi]
    B --> C[Python Code Block: Format & Process Results]
    C --> D[Generative Prompt Node: Summarize Findings]
    D --> E[Agent Output: Natural Language Response]
```
