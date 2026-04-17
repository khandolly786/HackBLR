import streamlit as st
import subprocess
import os
from fixer import fix_project

# ------------------ CONFIG ------------------
st.set_page_config(page_title="Dev Assistant", layout="wide")

if "output" not in st.session_state:
    st.session_state.output = ""

# ------------------ HEADER ------------------
st.title("🚀 Voice Dev Assistant")
st.markdown("### 🤖 Run • Debug • Fix • Automate")

# ------------------ SIDEBAR ------------------
st.sidebar.title("📊 Project Stats")

output = st.session_state.output

total_tests = output.count("::") if output else 0
failed_tests = output.lower().count("failed") if output else 0

st.sidebar.metric("Total Tests", total_tests)
st.sidebar.metric("Failures", failed_tests)

# ------------------ MAIN BUTTONS ------------------
col1, col2, col3 = st.columns(3)

# ▶️ Run Tests
with col1:
    if st.button("▶️ Run Tests"):
        result = subprocess.run(["pytest"], capture_output=True, text=True)
        output = result.stdout + result.stderr
        st.session_state.output = output

        st.subheader("📄 Test Output")
        st.code(output)

        if result.returncode == 0:
            st.success("✅ All tests passed")
        else:
            st.error("❌ Tests failed")

# 🔧 Auto Fix + Re-run
with col2:
    if st.button("🔧 Auto Fix & Re-run"):
        fix_result = fix_project()
        st.info(fix_result)

        result = subprocess.run(["pytest"], capture_output=True, text=True)
        output = result.stdout + result.stderr
        st.session_state.output = output

        st.subheader("📄 Updated Output")
        st.code(output)

        if result.returncode == 0:
            st.success("🎉 All tests fixed and passed!")
            st.balloons()
        else:
            st.warning("⚠️ Some issues still remain")

# 🧠 Explain Error
with col3:
    if st.button("🧠 Explain Error"):
        output = st.session_state.output.lower()

        if "assert" in output:
            st.info("❌ Assertion mismatch detected (expected ≠ actual).")
        elif "typeerror" in output:
            st.info("⚠️ Type mismatch error.")
        elif "importerror" in output:
            st.info("📦 Missing dependency.")
        elif "failed" in output:
            st.info("❌ Some tests failed due to logic issues.")
        else:
            st.success("✅ No major issues detected.")

# ------------------ COMMAND BOX ------------------
st.subheader("💬 Command Input (Simulated Voice)")

command = st.text_input("Type command: run / fix / explain")

if command:
    if "run" in command:
        st.info("👉 Click 'Run Tests'")
    elif "fix" in command:
        st.info("👉 Click 'Auto Fix & Re-run'")
    elif "explain" in command:
        st.info("👉 Click 'Explain Error'")

# ------------------ FILE VIEWER ------------------
st.subheader("📂 Project Files")

files = [f for f in os.listdir() if f.endswith(".py")]
selected_file = st.selectbox("Select file", files)

if selected_file:
    with open(selected_file) as f:
        st.code(f.read(), language="python")

# ------------------ LOGS ------------------
st.subheader("📄 Logs")

col4, col5 = st.columns(2)

# Show logs
with col4:
    if st.button("📂 Show Logs"):
        try:
            with open("logs.txt") as f:
                st.code(f.read())
        except:
            st.warning("No logs found")

# Download logs
with col5:
    try:
        with open("logs.txt", "rb") as f:
            st.download_button("⬇️ Download Logs", f, file_name="logs.txt")
    except:
        pass