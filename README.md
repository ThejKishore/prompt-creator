# PromptTemplate

A minimal Streamlit app to compose high‑quality prompts from reusable templates. Currently includes templates for Java and React. Users can edit the context, standards/guidelines, output format, and an example topic, then copy the final concatenated prompt.


```shell
 streamlit run streamlit_app/app.py
 ```

## Features
- Built with Streamlit only (no backend service required)
- Templates defined as structured JSON (Python dict) in `streamlit_app/templates.py`
- Editable fields with a single "Final Prompt" preview textarea

## Requirements
- Python 3.8+ (3.10 recommended)

## Setup
1. Clone the repository:
   - git clone <repo-url>
   - cd PromptTemplate
2. (Optional) Create and activate a virtual environment:
   - python -m venv .venv
   - On macOS/Linux: source .venv/bin/activate
   - On Windows (PowerShell): .venv\Scripts\Activate.ps1
3. Install dependencies:
   - pip install -r requirements.txt

## Run the app
- streamlit run streamlit_app/app.py

After the server starts, Streamlit will open your default browser at a local URL (e.g., http://localhost:8501). Use the UI to:
- Select a template (Java or React)
- Edit Context, Standards/Guidelines, Output Format
- Provide an Example Topic
- Copy the concatenated prompt from the "Final Prompt" textarea

## Docker
A slim Python Docker image is provided with Streamlit, FastAPI, Pydantic, Pandas, and Azure SDKs preinstalled, along with system CA certificates for outbound HTTPS.

Build the image:

- docker build -t prompt-template:slim .

Run the Streamlit app (port 8501):

- docker run --rm -p 8501:8501 prompt-template:slim

Optional: run a FastAPI app (if you add one) on port 8000 instead of Streamlit:

- docker run --rm -p 8000:8000 --entrypoint uvicorn prompt-template:slim your_module:app --host 0.0.0.0 --port 8000

### Docker Compose
Build and run using docker-compose (builds and tags image as `prompt-template:slim`):

- docker compose build
- docker compose up

Override ports if needed, e.g.:

- docker compose run -p 8502:8501 app

Notes:
- The image is based on python:3.11-slim-bookworm and installs `ca-certificates` with `update-ca-certificates` so HTTPS requests (e.g., to Azure) succeed by default.
- Installed Python packages (also mirrored in requirements.txt): streamlit, pydantic, pandas, fastapi, uvicorn[standard], azure-identity, azure-storage-blob.

## How to add a new prompt template
Templates live in `streamlit_app/templates.py` as a dictionary named `TEMPLATES`. Each template is a nested object with three fields: `context`, `standard`, and `output_format`.

1. Open `streamlit_app/templates.py`.
2. Add a new entry under `TEMPLATES` using a lowercase key for the template name.
3. Provide values for `context`, `standard`, and `output_format`.
4. Save the file.
5. Run or refresh the Streamlit app; select your new template by its display name (capitalize the first letter in the UI if desired).

Example: Add a Python template

TEMPLATES["python"] = {
    "context": "You are a senior Python developer tasked with creating a Python program that adheres to professional standards.",
    "standard": (
        "1. Follow PEP 8 for formatting, naming, and imports.\n"
        "2. Ensure code is readable and self-documenting; use meaningful names; comment only when necessary.\n"
        "3. Apply DRY; extract reusable logic into functions and comprehensions.\n"
        "4. Prefer idiomatic Python constructs; keep functions small (≤10 lines of logic).\n"
        "5. Write unit tests with pytest or unittest covering positive and negative cases."
    ),
    "output_format": (
        "- First, provide the complete Python source code for the main program.\n"
        "- Then, provide the complete unit test module.\n"
        "- Do not include any explanations—only runnable code."
    ),
}

Notes:
- The UI shows template names from a fixed list in `streamlit_app/app.py`. To expose the new template in the dropdown, add it to the `language` select options, e.g. `st.selectbox("Select Template", ["", "Java", "React", "Python"])` and ensure the key is the lowercase version of the label.
- Keys must match `.lower()` of the displayed label (e.g., label "Python" -> key "python").

## Project structure
- streamlit_app/
  - app.py — Streamlit UI
  - templates.py — All prompt templates (TEMPLATES dict)
- requirements.txt — Python dependencies
- Dockerfile — Build a slim Python image with Streamlit, FastAPI, Pydantic, Pandas, Azure SDKs, and CA certs preinstalled
- .dockerignore — Exclude local files from the Docker build context

## Troubleshooting
- Port already in use: pass a different port
  - streamlit run streamlit_app/app.py --server.port 8502
- Changes not visible: clear Streamlit cache
  - From the app menu: Rerun or Clear cache
- Virtual environment issues on Windows PowerShell:
  - Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

## Contributing
- Keep functions small and code readable.
- When adding templates, ensure the three fields are present and provide concise, actionable guidance.

## License
Specify your project license here (e.g., MIT).