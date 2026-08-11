# 🧮 CrewAI Math Agent (Square Root Calculator)

[![Python Version](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![CrewAI Framework](https://img.shields.io/badge/CrewAI-Single--Agent-FF4B4B?style=for-the-badge&logo=ai&logoColor=white)](https://www.crewai.com/)
[![LLM Powered](https://img.shields.io/badge/LLM-OpenRouter-6B46C1?style=for-the-badge&logo=openai&logoColor=white)](https://openrouter.ai/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

A clean and simple AI agent built using **CrewAI** that utilizes a custom math tool to compute the square root of 144 (`sqrt(144)`).

---

## 🌟 Highlights & Features

- 🤖 **Single Math Assistant Agent**: Focused AI agent tasked with executing mathematical operations.
- 🧮 **Custom Square Root Tool**: Uses Python's native `math.sqrt` via CrewAI's `@tool` decorator for precise numerical calculation.
- ⚡ **OpenRouter LLM Integration**: Uses high-performance LLM models (`openai/gpt-4o-mini`) via OpenRouter.
- 🪟 **Cross-Platform Compatibility**: UTF-8 stdout wrapping configured for smooth execution on Windows, macOS, and Linux.

---

## 🏗️ Architecture & Workflow

```mermaid
flowchart TD
    A[Main Script Execution] --> B[CrewAI Orchestrator]
    
    subgraph Agent Crew
        direction TB
        C[🤖 Math Assistant Agent] -->|Calls Tool| D[🧮 calculate_square_root Tool]
        D -->|Returns 12.0| C
    end
    
    B --> Agent Crew
    C --> E[Final Result: 12.0]
```

---

## 📂 Project Structure

```text
assignment-5/
├── main.py              # Single-agent CrewAI setup & math tool definition
├── requirements.txt     # Python dependency configuration (crewai, python-dotenv)
├── .env                 # Environment variables for API keys
├── .gitignore           # Git ignore patterns for Python & env files
└── LICENSE              # MIT License terms
```

---

## 🚀 Quick Start

### 1. Prerequisites

- **Python 3.10+**
- **OpenRouter API Key**

### 2. Environment Setup

Configure your `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_openrouter_api_key_here
```

### 3. Run the Agent

Execute `main.py`:

```bash
python main.py
```

### Output Example

```text
==================================================
Result: The square root of 144 is 12.0.
==================================================
```

---

## 📜 License

Distributed under the MIT License.


created my Daniyal