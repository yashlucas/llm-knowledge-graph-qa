# ✈️ Offline LLM-Powered Knowledge Graph QA System

A fully offline Question Answering (QA) system over an RDF knowledge graph using **LangChain**, **SPARQL**, and a **local LLM (LLaMA 3 via Ollama)**.

This project demonstrates a hybrid AI architecture combining:

- 🧠 Neural reasoning (LLMs)
- 🔎 Symbolic reasoning (SPARQL over RDF graphs)
- 🔐 Local inference (no OpenAI, no internet required)

---

## 🚀 Overview

The system allows users to ask natural language questions about a flight ontology stored in RDF/Turtle format.

It automatically:

1. Translates natural language → SPARQL query  
2. Executes the query on the RDF knowledge graph  
3. Uses a local LLM to generate a grounded answer  
4. Returns a human-readable response  

All processing runs entirely offline.

---

## 🏗️ Architecture

```
User Question
      ↓
LangChain (GraphSparqlQAChain)
      ↓
SPARQL Query Generation
      ↓
RDF Graph Execution (rdflib)
      ↓
Local LLM via Ollama (LLaMA 3 / Mistral)
      ↓
Final Answer
```

This architecture demonstrates a hybrid symbolic + neural AI system.

---

## ✨ Key Features

- Fully offline LLM inference (no API keys required)
- Natural language → SPARQL translation
- RDF/Turtle knowledge graph ingestion
- Hybrid reasoning (symbolic + neural)
- Interactive terminal-based interface
- Modular and extendable design

---

## 🧠 Technologies Used

- Python  
- LangChain  
- rdflib  
- SPARQL  
- RDF / Turtle (.ttl)  
- Ollama  
- LLaMA 3 / Mistral  

---

## 📂 Project Structure

```
llm-knowledge-graph-qa/
│
├── main.py
├── flight_ontology-materialized.ttl
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/llm-knowledge-graph-qa.git
cd llm-knowledge-graph-qa
```

---

### 2️⃣ Create virtual environment (recommended)

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Install and Run Ollama

Download Ollama:
https://ollama.com/download

Then run:

```bash
ollama run llama3
```

Wait until the `>>>` prompt appears.

---

### 5️⃣ Run the QA system

```bash
python main.py
```

---

## 💬 Example Questions

- How many flights are in the graph?
- What are the callsigns of all flights?
- List all airlines operating flights.
- Which cities are origin cities?
- How many distinct aircraft are in use?

---

## 🔐 Why Offline Matters

This project demonstrates secure, local deployment of LLM systems — particularly relevant for:

- Enterprise AI environments
- Privacy-sensitive domains
- On-premise deployments
- Regulatory-compliant systems (EU-focused)

---

## 🧪 Future Improvements

- Add vector embedding fallback (hybrid RAG)
- Build Streamlit web interface
- Add evaluation metrics for answer correctness
- Support multiple ontologies
- Add logging & monitoring pipeline
- Containerize using Docker

---

## 🎯 What This Project Demonstrates

- Knowledge Graph integration with LLMs  
- Natural language to structured query translation  
- Hybrid AI system design  
- Local model deployment with Ollama  
- End-to-end AI pipeline architecture  

---


