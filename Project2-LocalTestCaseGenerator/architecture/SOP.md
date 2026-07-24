# Technical SOP: Local LLM Testcase Generator

## 1. Goals
The goal of this system is to take a user's free-text software requirements or code snippets and deterministically generate a structured suite of test cases using a local instance of Llama 3.2 via Ollama.

## 2. Inputs & Outputs
- **Input:** User prompt (String) via Streamlit UI.
- **Output:** JSON object adhering exactly to the "Proper Template" schema, which is then parsed into readable Markdown.

## 3. Tool Logic & The A.N.T. 3-Layer Build

### Layer 1: Architecture (`architecture/`)
- Contains this SOP.
- Contains the system prompt template (currently in `prompt_template.py`) that strictly enforces the JSON schema.
- **Golden Rule:** If the JSON schema or prompt instructions change, this SOP and the templates must be updated first.

### Layer 2: Navigation & Decision Making (`app.py`)
- The Streamlit frontend acts as the routing layer.
- It takes the user input and passes it to the Tool layer.
- It handles the fallback logic (e.g., if the Ollama API is down, it routes the user to a fallback UI message).
- Once the Tool layer returns the JSON, this layer parses it and displays it.

### Layer 3: Tools (`tools/`)
- `ollama_client.py`: A deterministic Python script that wraps the `ollama` package.
- It includes a `check_ollama_status()` function to ensure connectivity (The Handshake).
- It includes a `generate_testcases()` function that strictly uses `format='json'` to enforce deterministic output from the probabilistic LLM.

## 4. Edge Cases & Fallbacks
- **Ollama Offline:** The `app.py` UI will catch this via `check_ollama_status()` and display a friendly error message instructing the user to run `ollama serve`.
- **Malformed JSON:** If the LLM hallucinates and breaks the JSON structure, the `ollama_client.py` will catch the `json.JSONDecodeError` and raise a safe exception that is displayed in the UI rather than crashing the server.

## 5. File Operations
- All intermediate or temporary file operations (if added in the future, such as saving testcases to disk before rendering) MUST use the `.tmp/` directory.
