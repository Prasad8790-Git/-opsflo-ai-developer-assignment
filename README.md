<<<<<<< HEAD
# OpsFlo AI Developer Assessment — Task 1 and Task 4

This repository contains two separate Python assessment implementations:

| Task | Project | Main technologies |
|---|---|---|
| Task 1 | Intelligent Maintenance Agent (Agentic AI + SQL) | Python, Gemini structured output (optional), rules fallback, Pydantic, SQLite |
| Task 4 | Maintenance Helpdesk (RAG) | Python, Sentence Transformers, ChromaDB, local Ollama |

## Repository structure

```text
opsflo-ai-developer-assignment/
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── models.py
│   ├── prompt.py
│   ├── database.py
│   ├── tests/
│   ├── sample_inputs/
│   ├── sample_outputs/
│   └── README.md
├── task-4-rag-assistant/
│   ├── main.py
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── llm_handler.py
│   ├── logger.py
│   ├── documents/
│   ├── sample_inputs/
│   ├── sample_outputs/
│   └── README.md
├── documentation/
│   ├── assumptions.md
│   ├── tradeoffs.md
│   ├── production_improvements.md
│   └── architecture.md
├── requirements.txt
└── .gitignore
```

## Quick start

Use Python 3.10 or newer. Each task can be installed and run independently.

### Task 1 — Intelligent Maintenance Agent

```bash
cd task-1-maintenance-agent
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
python main.py --complaint "The motor wiring is damaged and sparking."
python -m unittest discover -s tests -v
```

Gemini is optional. To enable it, copy `.env.example` to `.env` and set `GEMINI_API_KEY`. Without a key, the deterministic local rules fallback is used.

### Task 4 — Maintenance Helpdesk RAG

Install Ollama and pull the default model:

```bash
ollama pull llama3.2
cd task-4-rag-assistant
python -m venv .venv
# Activate the environment, then:
pip install -r requirements.txt
cp .env.example .env
python main.py --ingest
python main.py -q "Why is my conveyor belt vibrating?"
```

For interactive mode:

```bash
python main.py --chat
```

The Ollama service must be running locally. The first run also downloads the Sentence Transformers embedding model. See the Task 4 README for Windows and macOS/Linux setup details.

## Samples and validation

- Task 1 has four normal sample complaints, two classification edge cases, and an empty-input validation case. Sample output records are produced by the rules classifier and SQLite persistence.
- Task 4 has four normal questions and three grounding/abstention cases. Its sample output file contains excerpts copied from the supplied documents and illustrative expected answers. It is not represented as a live Ollama execution transcript.
- Run Task 1 tests from its folder using `python -m unittest discover -s tests -v`.
- Task 4 manual test cases are listed in `task-4-rag-assistant/TEST_CASES.md`.

## Documentation

See `documentation/architecture.md`, `documentation/assumptions.md`, `documentation/tradeoffs.md`, and `documentation/production_improvements.md`.

## Important limitations

Both tasks are educational prototypes. Task 1's classification is not safety-certified and does not inspect telemetry or asset criticality. Task 4's included documents are demonstration material, not manufacturer-approved procedures; its grounding prompt and retrieval filter cannot guarantee every generated answer is correct. Follow approved site procedures and qualified engineering judgement.

## GitHub submission checklist

1. Create a new GitHub repository (for example, `opsflo-ai-developer-assignment`).
2. Extract this project ZIP and open the repository root in a terminal.
3. Review the sample files and documentation; update your name/contact details only if the assessment requires them.
4. Confirm `.env`, `.venv`, Python caches, local SQLite data, ChromaDB index data, and generated logs are not staged.
5. Initialise Git, commit the project in meaningful steps, and push to your GitHub repository.

Example commands (run from the repository root):

```bash
git init
git add README.md requirements.txt .gitignore documentation task-1-maintenance-agent task-4-rag-assistant
git status
git commit -m "Add maintenance agent with validated SQL persistence"
git add .
git commit -m "Add grounded maintenance RAG assistant with local Ollama"
git branch -M main
git remote add origin https://github.com/<your-username>/opsflo-ai-developer-assignment.git
git push -u origin main
```

Replace `<your-username>` with your GitHub username. Do not commit secrets or claim a GitHub push until it has actually succeeded.
=======
# -opsflo-ai-developer-assignment
# Task-1: Intelligent Maintenance Agent (Agentic AI + SQL)

A Python application that accepts natural-language industrial maintenance complaints, classifies the issue, assigns a priority, returns structured JSON, and stores each result in SQLite.

## Features

- Accepts complaints through an interactive terminal or command-line argument.
- Classifies issues as `Electrical`, `Mechanical`, `Sensor`, or `Unknown`.
- Assigns `Low`, `Medium`, or `High` priority.
- Uses Google Gemini for LLM classification when configured.
- Falls back to a local rule-based classifier if Gemini is not configured or unavailable.
- Validates output with Pydantic.
- Stores complaint records in SQLite.
- Includes automated unit tests.

## Project Structure

```
intelligent-maintenance-agent/
├── main.py
├── classifier.py
├── database.py
├── prompt.py
├── models.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── database/
│   └── maintenance.db
├── outputs/
│   └── sample_output.json
└── tests/
    └── test_classifier.py
```

## Requirements

- Python 3.10 or newer
- pip
- A Gemini API key only if using LLM classification

## Installation (Windows PowerShell)

From your assignment folder:

```powershell
cd opsflo-ai-assignment
cd intelligent-maintenance-agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Configure Gemini (Optional)

The application works without a Gemini API key using the rule-based classifier.

To enable Gemini:
1. Copy `.env.example` and rename the copy to `.env`.
2. Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
ENABLE_RULE_FALLBACK=true
```

Keep `.env` private. Do not upload API keys to GitHub.

## Run the Application

Interactive mode:

```bash
python main.py
```

Enter a complaint when prompted. Type `exit` or `quit` to stop.

Process a single complaint:

```bash
python main.py --complaint "The motor is overheating and producing a burning smell."
```

## Example Input

```text
The motor is overheating and producing a burning smell.
```

## Example JSON Output

The explanation and `method` value may differ depending on whether Gemini or the rules fallback is used.

```json
{
    "id": 1,
    "complaint": "The motor is overheating and producing a burning smell.",
    "category": "Electrical",
    "priority": "High",
    "explanation": "Overheating and a burning smell indicate a potentially serious fault and immediate safety risk.",
    "method": "rules"
}
```

Required fields are `complaint`, `category`, and `priority`. The application also returns a database record ID, explanation, and classification method.

## 1. How Classification Works

1. `main.py` receives the user's complaint.
2. `classifier.py` sends the complaint to Gemini if an API key is configured.
3. Gemini is instructed to choose exactly one permitted category and priority.
4. If Gemini is unavailable, the application can use keyword-based rules as a fallback.
5. `models.py` validates the output with Pydantic.
6. The validated result is displayed as JSON and saved in SQLite.

### Issue Categories

| Category | Examples |
|---|---|
| Electrical | Damaged wiring, power failure, sparking, motor winding faults |
| Mechanical | Conveyor belts, bearings, gears, vibration, jams, abnormal noise |
| Sensor | Sensor failure, missing readings, incorrect measurements |
| Unknown | Insufficient information to identify the fault |

## 2. How Priority Is Assigned

| Priority | Meaning | Examples |
|---|---|---|
| High | Immediate safety concern or major operational disruption | Machine stopped, serious overheating, smoke, fire, sparking |
| Medium | Fault affects operation but no immediate severe hazard or stoppage is reported | Abnormal noise, vibration, unreliable readings |
| Low | Minor issue with no stated safety or production impact | Non-urgent maintenance observation |

These are demonstration assumptions. Real industrial sites must follow their approved safety and escalation procedures.

## 3. Why LLM-Based Classification Was Selected

Gemini can interpret different natural-language descriptions of similar faults instead of relying only on exact keywords. It can also provide a short explanation and structured output.

A rule-based fallback keeps the application usable without an API key or when the AI service is unavailable. Pydantic validates both paths so only permitted labels are accepted.

## 4. How SQL Storage Works

The project uses SQLite, which is included with Python and does not require a separate database server.

On first run, the application creates:

```text
database/maintenance.db
```

It creates a table named `maintenance_complaints`.

| Column | Description |
|---|---|
| `id` | Unique auto-incrementing complaint ID |
| `complaint` | Original complaint text |
| `category` | Classified issue category |
| `priority` | Assigned priority |
| `explanation` | Classification explanation |
| `method` | `gemini` or `rules` |
| `created_at` | UTC timestamp |

The database module creates the table, inserts validated records using parameterized SQL, commits the transaction, and provides a function to retrieve recent records.

## 5. Limitations

- Classification depends on the information in the complaint.
- Keyword rules may not recognise unfamiliar wording or complex faults.
- Gemini requires an API key, internet access, and service availability.
- AI classifications can be incorrect and should be reviewed for safety-critical situations.
- Priority is estimated from text; live machine telemetry and equipment criticality are not considered.
- The application records and prioritises complaints; it does not physically diagnose or repair equipment.

## 6. Production Improvements

- Integrate IoT sensors and live equipment telemetry.
- Include equipment IDs, asset criticality, and maintenance history.
- Build a web dashboard for complaints, trends, and maintenance status.
- Notify supervisors or technicians about high-priority complaints.
- Assign work orders based on technician skills and availability.
- Add authentication, role-based access, audit logs, and monitoring.
- Evaluate classification accuracy using a labelled dataset.
- Migrate to PostgreSQL for multi-user production workloads.
- Require human review and approved safety escalation for high-risk incidents.

## Safety Note

This is an educational maintenance-triage demonstration, not a safety-certified diagnostic system. It must not replace qualified engineering judgement, equipment isolation procedures, or workplace safety rules.

## Assignment Information

**Project:** Intelligent Maintenance Agent (Agentic AI + SQL)  
**Purpose:** Demonstrate natural-language complaint processing, AI/rule-based classification, priority assignment, structured JSON validation, and SQL persistence.
>>>>>>> origin/main


Subject: OpsFlo AI Developer Intern – Technical Assessment Submission

Dear OpsFlo Hiring Team,

I have completed the AI Developer Intern technical assessment and submitted my solutions for the following tasks:

Task 1 – Intelligent Maintenance Agent
Task 4 – Maintenance RAG Assistant

GitHub Repository:
https://github.com/Prasad8790-Git/-opsflo-ai-developer-assignment

The repository contains:

Structured source code for both selected tasks.
README files with setup and execution instructions.
Sample inputs and outputs.
Implementation and architecture documentation.
Assumptions, technical trade-offs, and potential production improvements.
Required dependencies and instructions to run and test the applications.

Thank you for providing this opportunity. I look forward to your feedback.

Best regards,
Durga Prasad