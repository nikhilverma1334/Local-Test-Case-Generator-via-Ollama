# ⚡ B.L.A.S.T. — Local LLM Test Case Generator

> **B**ehavior, **L**ogic, **A**nd **S**cenario **T**esting — powered by a fully local AI stack.

A privacy-first, offline-capable AI test case generator built with **Streamlit** + **Ollama (Llama 3.2)**. Describe any feature, requirement, or code snippet and instantly receive structured, professional QA test cases — **no cloud, no API keys, no data leaving your machine.**

---

## 📸 Preview

```
┌─────────────────────────────────────────────────────────────┐
│  ⚡ B.L.A.S.T. TestCase Generator        Powered by 🦙 Llama │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  You: "Login page with email + password validation"         │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐   │
│  │ ✅ Feature: Login | Tests Generated: 5               │   │
│  ├──────────────────────────────────────────────────────┤   │
│  │ [TC-001] Valid Login — Functional 🔴 P0              │   │
│  │ [TC-002] Wrong Password — Negative 🟡 P1             │   │
│  │ [TC-003] SQL Injection — Security 🔴 P0              │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                             │
│  [ Describe the feature or code snippet...            ▶ ]   │
└─────────────────────────────────────────────────────────────┘
```

---

## 🏗️ Architecture — The A.N.T. Three-Layer System

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER'S MACHINE (100% Local)                  │
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  TRIGGER LAYER — Streamlit Frontend  (app.py)               │   │
│  │                                                             │   │
│  │  ┌──────────────┐   ┌──────────────┐   ┌───────────────┐   │   │
│  │  │  Chat Input  │   │ Test Case UI │   │ Ollama Health │   │   │
│  │  │  (st.chat_   │   │ (Containers  │   │ Status Check  │   │   │
│  │  │   input)     │   │ + Columns)   │   │ (Error Guard) │   │   │
│  │  └──────┬───────┘   └──────▲───────┘   └───────────────┘   │   │
│  └─────────┼─────────────────-│───────────────────────────────┘   │
│            │ user prompt       │ structured JSON                    │
│            ▼                   │                                    │
│  ┌─────────────────────────────┴───────────────────────────────┐   │
│  │  NEXUS LAYER — Prompt Engineering & Parsing                 │   │
│  │              (architecture/prompt_template.py)              │   │
│  │                                                             │   │
│  │  ┌────────────────────────────────────────────────────┐    │   │
│  │  │  System Prompt Injection:                          │    │   │
│  │  │  "You are a QA Generator. Respond ONLY in JSON     │    │   │
│  │  │   matching this schema: { test_suite_summary,      │    │   │
│  │  │   test_cases: [id, title, type, priority,          │    │   │
│  │  │   preconditions, steps, expected_result] }"        │    │   │
│  │  └────────────────────────────────────────────────────┘    │   │
│  │                                                             │   │
│  │  ┌────────────────────────────────────────────────────┐    │   │
│  │  │  Response Parser:  json.loads(response_text)       │    │   │
│  │  │  → validates structure → returns typed dict        │    │   │
│  │  └────────────────────────────────────────────────────┘    │   │
│  └──────────────────────────────────────────────────────────┬─┘   │
│                                                              │      │
│            messages = [system_prompt + user_input]           │      │
│                                                              ▼      │
│  ┌───────────────────────────────────────────────────────────┐     │
│  │  ACTION LAYER — Ollama Integration  (tools/ollama_client) │     │
│  │                                                           │     │
│  │   ollama.chat(model='llama3.2', format='json')            │     │
│  │          │                         ▲                      │     │
│  │          ▼                         │                      │     │
│  │   ┌──────────────────────────────────────────────────┐   │     │
│  │   │   OLLAMA SERVER  (localhost:11434)                │   │     │
│  │   │                                                  │   │     │
│  │   │         ┌──────────────────┐                    │   │     │
│  │   │         │   llama3.2 Model │                    │   │     │
│  │   │         │  (runs on CPU/GPU│                    │   │     │
│  │   │         │   locally)       │                    │   │     │
│  │   │         └──────────────────┘                    │   │     │
│  │   └──────────────────────────────────────────────────┘   │     │
│  └───────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
Project2-LocalTestCaseGenerator/
│
├── 📄 app.py                          # Main Streamlit app — UI + chat loop
│
├── 📁 tools/
│   └── 📄 ollama_client.py            # Action Layer: Ollama API calls
│
├── 📁 architecture/
│   ├── 📄 prompt_template.py          # Nexus Layer: system prompt + JSON schema
│   └── 📄 SOP.md                      # Standard Operating Procedure doc
│
├── 📁 .streamlit/
│   └── 📄 config.toml                 # Streamlit server config (port, headless)
│
├── 📄 START_APP.bat                   # One-click launcher for Windows
├── 📄 requirements.txt                # Python dependencies
├── 📄 BLAST.md                        # Project design notes
└── 📄 README.md                       # This file
```

---

## 🔄 Data Flow — Step by Step

```
  User Types Requirement
          │
          ▼
  ┌───────────────────┐
  │  Streamlit Chat   │  "Login page with email/password validation"
  │  Input (app.py)   │
  └────────┬──────────┘
           │
           ▼
  ┌───────────────────────────────────┐
  │   Nexus Layer: Prompt Builder     │
  │   (architecture/prompt_template)  │
  │                                   │
  │   Wraps input with:               │
  │   • QA Expert persona             │
  │   • Strict JSON schema constraint │
  │   • Output format rules           │
  └────────────────┬──────────────────┘
                   │
                   ▼
  ┌───────────────────────────────────┐
  │   Action Layer: Ollama Client     │
  │   (tools/ollama_client.py)        │
  │                                   │
  │   ollama.chat(                    │
  │     model  = 'llama3.2',         │
  │     format = 'json'              │
  │   )                               │
  └────────────────┬──────────────────┘
                   │
                   ▼
  ┌───────────────────────────────────┐
  │   Ollama (localhost:11434)        │
  │   ┌───────────────────────────┐  │
  │   │  Llama 3.2 (local model)  │  │
  │   └───────────────────────────┘  │
  └────────────────┬──────────────────┘
                   │  Raw JSON response
                   ▼
  ┌───────────────────────────────────┐
  │   JSON Parser (json.loads)        │
  │   → Validates schema structure    │
  │   → Returns Python dict           │
  └────────────────┬──────────────────┘
                   │
                   ▼
  ┌───────────────────────────────────┐
  │   Streamlit Renderer (app.py)     │
  │   render_testcases_native()       │
  │                                   │
  │   • st.info()  → Summary card     │
  │   • st.container(border=True)     │
  │     → One card per test case      │
  │   • st.success() → Expected result│
  └───────────────────────────────────┘
```

---

## 📊 Output Schema

Every generated response strictly follows this JSON schema:

```json
{
  "test_suite_summary": {
    "feature": "Login Page Validation",
    "total_tests": 5
  },
  "test_cases": [
    {
      "id": "TC-001",
      "title": "Successful login with valid credentials",
      "type": "Functional",
      "priority": "P0",
      "preconditions": [
        "User account exists in the system",
        "Application is accessible at /login"
      ],
      "steps": [
        "1. Navigate to the login page",
        "2. Enter a valid registered email address",
        "3. Enter the correct password",
        "4. Click the 'Login' button"
      ],
      "expected_result": "User is redirected to the dashboard. Session token is set."
    }
  ]
}
```

| Field | Values |
|---|---|
| `type` | `Functional` \| `Negative` \| `Boundary` \| `Security` |
| `priority` | `P0` (Critical) \| `P1` (High) \| `P2` (Medium) |

---

## 🚀 Quick Start

### Prerequisites

| Requirement | Version | Notes |
|---|---|---|
| Python | 3.10+ | [python.org](https://python.org) |
| Ollama | Latest | [ollama.ai](https://ollama.ai) |
| llama3.2 model | — | `ollama pull llama3.2` |

### 1. Clone the Repository

```bash
git clone https://github.com/nikhilverma1334/Local-Test-Case-Generator-via-Ollama.git
cd Local-Test-Case-Generator-via-Ollama
```

### 2. Start Ollama & Pull the Model

```bash
# Start Ollama server (if not running as a background service)
ollama serve

# In a new terminal, pull the model
ollama pull llama3.2
```

### 3. Set Up Python Environment

```bash
# Create a virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Launch the App

**Windows (One-Click):**
```
Double-click START_APP.bat
```

**Manual / macOS / Linux:**
```bash
streamlit run app.py
```

Open your browser to **http://localhost:8501** 🎉

---

## 🛡️ Architectural Invariants (Non-Negotiables)

| Rule | Description |
|---|---|
| 🔒 **Local Only** | All inference runs on `localhost:11434`. Zero data leaves the machine. |
| 📌 **Model Pinning** | Always uses `llama3.2` unless explicitly overridden in code. |
| 🚨 **Fail-Safe UI** | If Ollama is unreachable, the app shows a clear error — it never silently fails. |
| 📐 **Structured Output** | Ollama's `format='json'` mode is enforced to guarantee valid JSON output. |

---

## 🧩 Component Breakdown

### `app.py` — Trigger Layer (Frontend)
- Streamlit chat interface with persistent session history
- `render_testcases_native()` — renders structured test cases using native Streamlit components (no raw HTML)
- Ollama health check on startup with user-friendly error message

### `architecture/prompt_template.py` — Nexus Layer
- Defines the canonical `SCHEMA_TEMPLATE` (the "Proper Template" from the project constitution)
- `get_system_prompt()` — injects the schema into the system role message to enforce JSON output

### `tools/ollama_client.py` — Action Layer
- `check_ollama_status()` — pings Ollama's `list()` API as a lightweight health check
- `generate_testcases()` — sends the engineered prompt to `llama3.2` with JSON format enforcement and parses the response

---

## 🔧 Configuration

**`.streamlit/config.toml`**
```toml
[server]
fileWatcherType = "none"   # Improves performance in venv environments
headless = false

[browser]
gatherUsageStats = false   # Privacy — no telemetry
serverAddress = "localhost"
serverPort = 8501
```

---

## 📦 Dependencies

```
streamlit       # Web UI framework
ollama          # Python client for Ollama API
```

Install with:
```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit your changes: `git commit -m "feat: add my feature"`
4. Push to the branch: `git push origin feature/my-feature`
5. Open a Pull Request

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">

**Built with ❤️ using Streamlit + Ollama + Llama 3.2**

*All inference is local. Your data stays yours.*

</div>
