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
