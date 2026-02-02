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

## 📁 Repository Structure

```text
watsonxai-orchestrate-agent/
│
├── README.md               # Project documentation
├── tool.yaml               # YAML definition for custom tool (SerpApi Patent Search)
├── flow.py                 # Python code block logic for data flow
├── sample_input.csv        # Example input data for testing
└── docs/
    └── architecture.png    # Architecture diagram (workflow visualization)
```

## How It Works

1. User provides a query (e.g., "Search for patents on solar efficiency").

2. The YAML tool calls SerpApi to fetch patent data.

3. The Python flow node processes and formats the results.

4. The Generative Prompt node summarizes the findings using watsonx.ai..

5. The agent returns a natural language response with insights.

## 🎯 Use Cases

- Patent landscape analysis

- Accessibility research automation

- FAQ answering with generative summaries

- Extendable to WhatsApp bots, CLI tools, or browser extensions

## 📽️ Demo

We submitted:

- [PDF documentation](https://drive.google.com/file/d/1INb30evcLgyyPiDbDI-nJ3fr4xS2wEKM/view?usp=sharing)

- [Video demo](https://drive.google.com/file/d/1jVL2sUqy7sAyRLw83RPEwthL3SDAQHso/view?usp=sharing)

## 🧩 Future Enhancements

- Add embeddings + vector database for semantic search

- Deploy agent as an API endpoint for external apps

- Extend to multiple domains (legal, healthcare, accessibility)

## 🙌 Credits

Built by Team [The DataMind Squad] during the IBM AI Demystified Hackathon.

Research Agent design, Built Search Google Patents via SerpApi 2 tool, and Python flow: Deeba

Additional agents: [Tshepo Nchabeleng](https://www.linkedin.com/in/tshepo-nchabeleng-3b4807348/)

AI Agent Architect track: [Abdul Razak Bilal](https://www.linkedin.com/in/abdul-razak-bilal/)

AI Developer Tools track: [Aleena Azeem](https://www.linkedin.com/in/aleena-azeem/), [Kanishk Goel]()
