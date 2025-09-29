import streamlit as st
try:
    from .templates import TEMPLATES  # when run as a package/module
except Exception:
    from templates import TEMPLATES  # when run with `streamlit run streamlit_app/app.py`

st.set_page_config(page_title="Prompt Template Creator", layout="centered")
st.title("🧠 Prompt Template Creator")

# --- Language Selector ---
language = st.selectbox("Select Template", ["", "Java", "React"])

# Template fields state
template_data = None
context = ""
standard = ""
output_format = ""
topic = "Write a Java program that reads a list of Employee passed as input, Employee record has name,age,sex,department use thename,age,sex as the unique identifier, removes duplicates, sorts them in descending order, and prints them. Include unit tests for: - Null or empty input - Lists with duplicates - Already sorted lists - Mixed order input"

if language:
    lang_key = language.lower()
    template_data = TEMPLATES.get(lang_key)
    if not template_data:
        st.error("Template not found.")
    else:
        context = template_data.get("context", "")
        standard = template_data.get("standard", "")
        output_format = template_data.get("output_format", "")

# --- Editable Fields ---
if template_data:
    st.subheader("🧩 Configure Template")
    with st.form("template_form", clear_on_submit=False):
        context = st.text_area("Context", value=context, height=120)
        standard = st.text_area("Standards/Guidelines", value=standard, height=220)
        output_format = st.text_area("Output Format", value=output_format, height=140)
        topic = st.text_area("Example Topic (Replaceable)", value=topic, height=160)
        submitted = st.form_submit_button("Generate Final Prompt")
    if submitted:
        prompt_lines = []
        if context:
            prompt_lines.append(context.strip())
        if standard:
            prompt_lines.append("## Requirements:\n" + standard.strip())
        if output_format:
            prompt_lines.append("## Output Format:\n" + output_format.strip())
        if topic:
            prompt_lines.append("## Example Topic (Replaceable):\n" + topic.strip())
        st.session_state["final_prompt"] = "\n\n".join(prompt_lines)

# --- Final Prompt Preview ---
final_prompt = st.session_state.get("final_prompt", "")
if final_prompt:
    st.subheader("🎨 Final Prompt")
    st.text_area("Final Prompt", value=final_prompt, height=300)
