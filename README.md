# AI Travel Planner (Django + LangGraph)

A robust travel itinerary system featuring a **Privacy Guard** and a **Router Pattern** for optimal LLM selection.

*Project created between November 2025 - January 2026.*

## Architecture & Patterns
- **Privacy Guard (Microsoft Presidio)**: Automatic PII masking (names, emails, locations) before sending data to LLMs.
- **Router Pattern**: Dynamically selects between specialized LLMs (**Qwen 3.6** vs **Llama 3.1 8B**) based on query complexity.
- **Reflection Loop**: Self-correcting cycle where a **Llama 3.3 70B** "Validator" agent critiques the plan until it meets quality standards.

## Tech Stack
- **Django**: Enterprise-ready backend.
- **LangGraph**: Stateful multi-agent graph orchestration.
- **Groq**: Primary provider for high-speed inference (Llama & Qwen).
- **Microsoft Presidio**: Advanced PII analysis and anonymization.
- **DeepEval & LangSmith**: Integrated testing (DeepEval) and observability (LangSmith).
- **RAG (Retrieval-Augmented Generation)**: Uses FAISS and HuggingFace Embeddings for custom knowledge injection.
- **MCP (Model Context Protocol)**: Implemented via **FastMCP** to provide live tools (Weather, Visa, Currency) to agents.

## How to Use
1. **Start the server**:
   ```bash
   python manage.py runserver 8002
   ```
2. **Plan a Trip (Safe Mode)**:
   Submit a POST request to `http://127.0.0.1:8002/api/plan/`.
   **Example Payload with PII**:
   ```json
   {
       "destination": "I am Alice Smith and I want to visit Paris",
       "duration": 7,
       "interests": ["art", "wine"]
   }
   ```
3. **The Result**: 
   *   **Privacy Guard**: Before reaching the LLM, the name "Alice Smith" will be masked as `<PERSON>`.
   *   **Router Pattern**: Since the duration is > 5 days (complex), it will use **Qwen 3.6 27B** via Groq to generate the plan.
   *   **Reflection**: The **Llama 3.3 70B** Validator will review the plan to ensure all interests are met.

## Testing RAG & MCP
- **RAG (Knowledge Injection)**:
  - Add a PDF/Text about "Hidden Parks in Berlin" to `data/trips/`.
  - Request: `{"destination": "Berlin", "duration": 3}`.
  - The agent will combine RAG facts with LLM knowledge.
- **MCP (Travel Tools)**:
  - Ask: *"What is the weather in Paris?"* (Calls `get_weather`).
  - Ask: *"Check visa for a Spanish citizen visiting USA"* (Calls `check_visa_requirements`).
  - Ask: *"Convert 100 EUR to USD"* (Calls `currency_converter`).

## Setup (Quick Start with UV)
1. **Virtual Environment**:
   ```bash
   # Install uv first if you haven't: pip install uv
   uv venv
   # Windows
   .venv\Scripts\activate
   # Linux/macOS
   source .venv/bin/activate
   ```
2. **Install dependencies**:
   ```bash
   uv pip install -r requirements.txt
   ```
3. **Configure environment**: Create a `.env` file with `GROQ_API_KEY`, `HUGGINGFACE_API_KEY` (for embeddings), `DJANGO_SECRET_KEY` and `LANGCHAIN_API_KEY`.
   - **Groq Setup**: Ensure your model IDs in `core/llm.py` match the 2026 decommissioned list (Qwen 3.6+, Llama 3.3+).
   - **Hugging Face Token Setup**:
     - Go to [Hugging Face Settings > Tokens](https://huggingface.co/settings/tokens).
     - Create a **Fine-grained Token** (recommended) or a classic token.
     - **Required Permissions**: Under the **Inference** scope, ensure **"Make calls to Inference Providers"** and **"Make calls to your Inference Endpoints"** are checked.
     - Copy the token and add it to your `.env`: `HUGGINGFACE_API_KEY=hf_...`
4. **Database Setup**:
   ```bash
   python manage.py migrate
   ```
5. **Run Application**:
   ```bash
   python manage.py runserver 8002
   ```

## Future Enhancements
- [ ] **API Integration**: Connect to a real travel API.
- [ ] **Visual Map**: Generate a map view of the itinerary.
- [ ] **Reflection Logic**: Implement the `verify_itinerary` node to check feasibility.
