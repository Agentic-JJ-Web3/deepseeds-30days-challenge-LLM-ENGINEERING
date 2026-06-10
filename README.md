# LLM Engineering Learning Plan & Path
Welcome to my 30-day intensive leaning repository for **LLM ENGINEERING**. This path is designed to transition from understanding raw language models to building, optimizing, and deploying production-ready AI applications

---

## Core Focus and Tools
* **What it is:** Building AI features using APIs, chaining calls intelligently, managing costs, streaming response abd shipping production-grade applications
* **Core Tools:** OpenAI Platform, Authropic Claude API, Gemini, LangChain, FastAPI, Streamlit, Tenacity, LangSmith.

LLM Engineering
├── Prompt Engineering (Zero/Few-shot, Chain-of-Thought, System Prompts)
├── API Integration (OpenAI, Anthropic, Gemini, LangChain)
├── Application Layer (FastAPI Backend, Streaming, Streamlit Frontend)
├── Production Readiness (Cost Management, Error Handling, Tool Use)

---

## 📅 Roadmap & Syllabus

### 🌆 Week 1 — Foundation (Days 1–7)
Focus: Setup, prompting fundamentals, cost estimation, streaming, and basic UI.

- [ ] **Day 1: Environment Setup & API Access**
  - Install Python 3.11+, set up virtual environment.
  - Install core packages (`openai`, `anthropic`, `langchain`, `fastapi`, `streamlit`, `python-dotenv`).
  - Create `.env` file and test basic "Hello World" API calls.
- [ ] **Day 2: Prompt Engineering Fundamentals**
  - Study system messages, user messages, and assistant prefill.
  - Practice zero-shot, few-shot, and Chain-of-Thought (CoT) prompting.
  - Compare outputs in `learnings.md`.
- [ ] **Day 3: Tokens, Context Windows & Costs**
  - Use `tiktoken` to count tokens.
  - Study limits: GPT-4o (128k), Claude Sonnet (200k), Gemini (1M).
  - Build a script to estimate cost per API call before sending.
- [ ] **Day 4: Streaming & Async Calls**
  - Implement `stream=True` for OpenAI and Anthropic.
  - Convert calls to async using `asyncio` for simultaneous handling.
  - Stream a story word-by-word into a Streamlit UI.
- [ ] **Day 5: LangChain Basics**
  - Master `ChatOpenAI`, `PromptTemplate`, `LLMChain`, and `RunnableSequence`.
  - Build a two-step chain: Topic ➡️ Blog Title ➡️ Intro Paragraph.
- [ ] **Day 6: Building a Streamlit App**
  - Build a local conversational chatbot with multi-turn history.
  - Add customizable system prompts and token tracking per message.
- [ ] **Day 7: Sunday Presentation (Week 1)**
  - Present the chatbot demo, cost logic, and Git commits to the community.

### 🛠️ Week 2 — Building (Days 8–14)
Focus: Backends, multi-model routers, structured JSON, tool use, and resilience.

- [ ] **Day 8: FastAPI Backend for LLMs**
  - Wrap LLM calls in a REST API.
  - Create endpoints: `POST /chat`, `POST /chat/stream`, and `GET /models`.
- [ ] **Day 9: Multi-Model Routing**
  - Build an automated router based on prompt length and task type.
  - Route short tasks to GPT-4o-mini, reasoning to Claude Sonnet, and heavy documents to Gemini Flash.
- [ ] **Day 10: Structured Outputs**
  - Force JSON responses using Pydantic and `response_format={"type": "json_object"}`.
  - Build a profile information extractor (`{name, age, job, city}`).
- [ ] **Day 11: Function Calling / Tool Use**
  - Teach the LLM to use external functions like `get_weather` and `search_web`.
  - Implement full loop: Model requests tool ➡️ Execute tool ➡️ Return result ➡️ Final answer.
- [ ] **Day 12: Conversation Memory**
  - Implement and compare: Full history, sliding window (last N), and summary memory.
  - Integrate summary memory into the Day 6 chatbot.
- [ ] **Day 13: Error Handling & Retries**
  - Implement exponential backoff using `tenacity`.
  - Add API rate-limit handling and model fallbacks (OpenAI ➡️ Anthropic).
- [ ] **Day 14: Sunday Presentation (Week 2)**
  - Demo the FastAPI backend, intelligent routing, and error-handling architecture.

### 🧪 Week 3 — Deepening (Days 15–21)
Focus: Advanced orchestration, prompt optimization, caching, and open-source contribution.

- [ ] **Day 15: LangChain Expression Language (LCEL)**
  - Refactor workflows using the pipe operator (`|`).
  - Implement `RunnableParallel` and `RunnableBranch` for parallel/conditional execution.
- [ ] **Day 16: Prompt Management & Templates**
  - Store and version prompts in `.yaml`/`.json` files.
  - Build a prompt registry class to load, version, and log prompts.
- [ ] **Day 17: LLM Caching**
  - Implement `InMemoryCache` and `SQLiteCache` via LangChain.
  - Benchmark time/cost savings on repeated queries.
- [ ] **Day 18: Open Source Contribution Day**
  - Find a `good first issue` on the `python-langchain/langchain` repo.
  - Read code, write a fix, and submit a PR.
- [ ] **Day 19: Advanced Prompt Patterns**
  - Implement ReAct (Reason + Act), Self-Consistency, and Tree-of-Thought (ToT) loops.
- [ ] **Day 20: Cost Optimization & Monitoring**
  - Build a cost dashboard tracking per-user, per-endpoint, and per-model statistics.
  - Apply prompt compression, context pruning, and batching.
- [ ] **Day 21: Sunday Presentation (Week 3)**
  - Present cost optimization charts and discuss the open-source PR process.

### 🏆 Week 4 — Mastery & Capstone (Days 22–30)
Focus: Final project integration.

- [ ] **Days 22–27: Capstone Project Build**
  - Build a production-grade application combining all learned concepts.
  - Features: Multi-model routing, tool use, structured JSON, caching, memory, error handling.
  - Architecture: FastAPI backend + Streamlit frontend.
- [ ] **Days 28–30: Testing, Deployment & Final Presentation**
  - Final polish, deployment, and graduation demo.

---

## 📈 Progress Log

Document daily logs, architectural changes, and key takeaways inside the `learnings.md` file.

* **Current Status:** 🟢 Week 1 Setup
* **Completed Days:** 1 / 30

## Progress

| Day | Date | Topic | Status | Key Output |
|-----|------|-------|--------|------------|
| 01 | 2026-06-08 | Environment Setup | ✅ | Gemini + Groq responding, venv configured |
| 02 | 2026-06-09 | Prompt Engineering| ✅ | 3 technics compared & learning documented |


