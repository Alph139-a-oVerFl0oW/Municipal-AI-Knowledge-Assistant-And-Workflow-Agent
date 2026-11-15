
# Municipal AI Knowledge Assistant & Workflow Agent

**LLM | RAG | Agentic AI | Workflow Automation**

An AI-powered knowledge assistant designed for German municipal administrations (*Stadtverwaltung*). The system helps public administration employees retrieve internal information, understand administrative procedures, and automate repetitive administrative workflows using Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and Agentic AI.

---

## 1. Project Overview

Municipal administrations manage large volumes of information, including regulations, administrative guidelines, application forms, procedural documents, and internal policies.

Finding relevant information across different documents and systems can be time-consuming for public administration employees.

This project aims to build an intelligent AI assistant that provides reliable, context-aware answers based on municipal knowledge sources and supports employees in executing repetitive administrative tasks.

### Example Use Case

An employee receives the following enquiry:

> "A citizen wants to register a new business in Munich. What documents are required, what is the procedure, and which department handles this application?"

Instead of manually searching through multiple PDFs, websites, and internal documents, the employee can ask the AI assistant.

The system retrieves relevant information, identifies the applicable administrative procedure, provides answers with document citations, and suggests the next steps.

---

## 2. Project Objectives

- Develop an intelligent knowledge retrieval system for municipal administration.
- Implement RAG-based question answering with source citations and page references.
- Build specialised AI agents for information retrieval and administrative workflows.
- Automate repetitive administrative tasks using agentic workflows.
- Provide a centralised dashboard for employees.
- Evaluate LLM performance, retrieval accuracy, hallucination rates, latency, and operational costs.

---

## 3. Core Features

### 3.1 Intelligent Knowledge Retrieval (RAG)

Enable employees to search and retrieve information from municipal knowledge sources.

**Features:**
- Upload administrative PDFs, regulations, guidelines, and internal documents.
- Extract and process document content.
- Split documents into meaningful chunks.
- Generate embeddings and index document content.
- Retrieve relevant information using semantic search.
- Generate context-aware answers using LLMs.
- Display source documents, citations, and page references.
- Support document updates and re-indexing.

### 3.2 AI Agents & Tool Integration

Implement specialised agents to handle different administrative responsibilities.

| Agent | Responsibility |
|---|---|
| Information Retrieval Agent | Searches municipal knowledge sources and retrieves relevant information. |
| Procedure Analysis Agent | Identifies relevant administrative procedures and required documents. |
| Department Routing Agent | Identifies the responsible department for an administrative request. |
| Workflow Agent | Coordinates multi-step administrative workflows. |
| Task Management Agent | Creates tasks and prepares assignments for the responsible department. |
| Notification Agent | Generates email drafts, notifications, and status updates. |

Agents operate within defined permissions and approval boundaries.

### 3.3 Multi-Step Workflow Automation

Automate repetitive administrative processes through coordinated AI agents.

**Example workflow:**

1. An employee receives a citizen enquiry.
2. The AI identifies the type of request.
3. The retrieval agent searches relevant municipal documents.
4. The procedure agent identifies the applicable administrative procedure.
5. The department routing agent identifies the responsible department.
6. The task agent prepares a task and suggested assignment.
7. An employee reviews and approves the proposed action.
8. The system creates the task and generates a notification.

### 3.4 Employee Dashboard

A centralised interface for municipal employees.

**Dashboard components:**
- AI-powered conversational interface.
- Conversation history.
- Pending and completed tasks.
- Workflow status and progress.
- Frequently requested administrative information.
- Source documents and citations.
- Task review and approval interface.
- Document management interface.

### 3.5 Quality Evaluation & Benchmarking

Evaluate different LLMs and RAG configurations to identify the most suitable architecture.

**Evaluation criteria:**

| Evaluation Area | Metrics |
|---|---|
| Retrieval Performance | Precision@K, Recall@K, MRR |
| Answer Quality | Correctness, relevance, completeness |
| Hallucination | Unsupported claim rate |
| Citation Quality | Citation accuracy and source coverage |
| Performance | Response latency |
| Cost Efficiency | API cost per query |
| Model Comparison | GPT vs Gemini vs Qwen |

Develop a dedicated evaluation dataset containing municipal administration questions, reference answers, and relevant source documents.

---

## 4. System Architecture

The proposed architecture consists of five major layers:

1. **Frontend Layer:** Employee dashboard and conversational interface.
2. **Backend Layer:** API services, authentication, and business logic.
3. **AI Orchestration Layer:** LLMs, RAG pipelines, and specialised agents.
4. **Data Layer:** PostgreSQL, vector database, and document storage.
5. **Monitoring Layer:** Logging, tracing, performance monitoring, and evaluation.

### High-Level Architecture

```mermaid
flowchart TD
    A[Municipal Employee] --> B[React / Next.js Dashboard]
    B --> C[FastAPI Backend]

    C --> D[LangGraph Agent Orchestrator]

    D --> E[Information Retrieval Agent]
    D --> F[Procedure Analysis Agent]
    D --> G[Department Routing Agent]
    D --> H[Workflow and Task Agent]
    D --> I[Notification Agent]

    E --> J[RAG Pipeline]
    J --> K[Document Processing]
    K --> L[Embedding Model]
    L --> M[Qdrant / pgvector]

    J --> N[Municipal Documents]

    E --> O[LLM Provider]
    F --> O
    G --> O
    H --> O
    I --> O

    H --> P[Human Approval]
    P --> Q[PostgreSQL]
    I --> R[Email / Notification Services]

    C --> S[Langfuse Monitoring]
```

---

## 5. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | React / Next.js |
| LLM Providers | OpenAI GPT, Google Gemini, Qwen |
| RAG Framework | LlamaIndex / LangChain |
| Agent Orchestration | LangGraph |
| Embedding Models | Sentence Transformers / API-based embeddings |
| Vector Database | Qdrant / PostgreSQL with pgvector |
| Relational Database | PostgreSQL |
| Document Processing | PyMuPDF, Unstructured |
| Authentication | OAuth 2.0 / Role-Based Access Control |
| Deployment | Docker, AWS |
| Monitoring & Tracing | Langfuse, Prometheus |

---

## 6. Proposed Project Structure

```text
Municipal-AI-Knowledge-Assistant-And-Workflow-Agent/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── agents/
│   │   │   ├── retrieval_agent.py
│   │   │   ├── procedure_agent.py
│   │   │   ├── department_agent.py
│   │   │   ├── workflow_agent.py
│   │   │   └── notification_agent.py
│   │   ├── rag/
│   │   │   ├── ingestion.py
│   │   │   ├── chunking.py
│   │   │   ├── embeddings.py
│   │   │   └── retrieval.py
│   │   ├── services/
│   │   ├── database/
│   │   ├── models/
│   │   └── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── dashboard/
│   │   └── services/
│   ├── package.json
│   └── Dockerfile
│
├── documents/
│   └── sample_documents/
│
├── evaluation/
│   ├── test_dataset.json
│   ├── retrieval_evaluation.py
│   └── llm_benchmark.py
│
├── monitoring/
│
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

## 7. Example Interaction

**Employee Query:**

"What documents are required to register a new business in Munich?"

**Expected AI Response:**

The assistant should:

1. Identify the request as a business registration enquiry.
2. Retrieve the relevant official municipal information.
3. Identify the applicable registration procedure.
4. List the required documents based on verified sources.
5. Identify the responsible department.
6. Provide links, source references, and page citations where available.
7. Suggest the next administrative steps.

**Important:** Answers must distinguish between verified information, missing information, and AI-generated suggestions. The system must not invent legal requirements or automatically make legally binding administrative decisions.

---

## 8. Security, Privacy & Responsible AI

Since the system is intended for public administration, security and reliability are essential.

Key considerations:

- Role-Based Access Control (RBAC).
- Secure authentication and authorisation.
- Encryption of sensitive data.
- GDPR-compliant data processing.
- Audit logs for agent actions.
- Human approval before executing administrative tasks.
- Protection against prompt injection and malicious documents.
- Source-grounded answers and citation verification.
- Clear separation between public and internal documents.
- Data retention and access control policies.

The system should follow a human-in-the-loop approach for sensitive or consequential administrative decisions.

---

## 9. Development Roadmap

| Phase | Development Milestone | Status |
|---|---|---|
| Phase 1 | Project setup and system architecture | Planned |
| Phase 2 | Document ingestion and preprocessing | Planned |
| Phase 3 | RAG pipeline and semantic search | Planned |
| Phase 4 | LLM integration and citation generation | Planned |
| Phase 5 | Specialised AI agents using LangGraph | Planned |
| Phase 6 | Workflow automation and task management | Planned |
| Phase 7 | Employee dashboard development | Planned |
| Phase 8 | LLM benchmarking and evaluation | Planned |
| Phase 9 | Security, testing, and deployment | Planned |

---

## 10. Future Enhancements

- Multilingual support (German and English).
- German administrative terminology understanding.
- Integration with existing municipal management systems.
- Voice-based interaction for employees.
- Automated document classification.
- Advanced hybrid search and reranking.
- Integration with municipal APIs.
- Knowledge graph-based administrative relationships.
- Support for additional municipalities.

---

## 11. Project Goals

The ultimate goal is to develop a reliable, modular, and extensible AI assistant that reduces manual information searches, improves access to administrative knowledge, and supports public administration employees through intelligent workflow automation.

**Project Focus:** Applied LLMs, Retrieval-Augmented Generation, Agentic AI, Multi-Agent Systems, and Responsible AI for Public Administration.


