# Municipal-AI-Knowledge-Assistant-And-Workflow-Agent
 LLM + Agentic AI



Project concept

Build an AI assistant for a German municipality (Stadtverwaltung) that helps public administration employees find internal information, understand administrative procedures and execute repetitive tasks.

Imagine an employee receives a question:

"A citizen wants to register a new business in Munich. What documents are required, what is the procedure, and which department handles this application?"

Instead of searching through different PDFs, websites and internal documents, the employee asks the AI assistant.

Core features

1. Intelligent knowledge retrieval (RAG)
- Upload administrative PDFs, regulations, guidelines and internal documents.
- Extract and index information using embeddings.
- Retrieve relevant information using semantic search.
- Generate answers with document citations and page references.
2. AI agents and tool integration
- An information retrieval agent searches internal knowledge.
- A workflow agent identifies the appropriate administrative procedure.
- A task agent creates tasks and assigns them to the appropriate department.
- A notification agent generates emails and status updates.
3. Multi-step workflow automation

   Example:

   Citizen enquiry → AI identifies the request → retrieves relevant regulations → identifies the responsible department → creates a task → employee reviews and approves.

4. Employee dashboard
- Conversation history.
- Pending tasks.
- Frequently requested information.
- Workflow status.
- Source documents and citations.
5. Quality evaluation
- Compare GPT, Gemini and open-source models.
- Measure retrieval precision, answer correctness and hallucination rate.
- Evaluate response latency and API costs.
- Build a test dataset with expected answers.
Suggested technology stack
Component	Technology
Backend	Python, FastAPI
Frontend	React / Next.js
LLM	GPT / Gemini / Qwen
RAG	LlamaIndex or LangChain
Vector database	Qdrant or pgvector
Database	PostgreSQL
Agent orchestration	LangGraph
Deployment	Docker, AWS
Monitoring	Langfuse, Prometheus"

