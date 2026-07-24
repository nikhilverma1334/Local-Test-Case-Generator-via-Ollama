import streamlit as st
import json
from tools.ollama_client import check_ollama_status, generate_testcases

def render_testcases_native(data: dict):
    """
    Renders the JSON data using purely native Streamlit components.
    This entirely avoids the HTML/Markdown code-block parsing issues.
    """
    summary = data.get("test_suite_summary", {})
    feature = summary.get("feature", "Unknown Feature")
    total = summary.get("total_tests", 0)
    
    # Render Summary using native info box
    st.info(f"**🎯 Feature:** {feature}  \n**Generated Test Cases:** {total}", icon="✅")
    
    st.divider()
    
    # Render Test Cases
    test_cases = data.get("test_cases", [])
    for tc in test_cases:
        # Use native container with border (Streamlit 1.30+)
        with st.container(border=True):
            st.subheader(f"[{tc.get('id', 'N/A')}] {tc.get('title', 'Untitled')}")
            
            # Badges using columns and captions
            col1, col2 = st.columns(2)
            with col1:
                st.caption(f"**Type:** {tc.get('type', 'N/A')}")
            with col2:
                # Add some color emojis for priority
                priority = tc.get('priority', 'P2')
                p_icon = "🔴" if priority.upper() == 'P0' else "🟡" if priority.upper() == 'P1' else "🟢"
                st.caption(f"**Priority:** {p_icon} {priority}")
            
            # Preconditions
            st.markdown("##### Preconditions")
            preconditions = tc.get("preconditions", [])
            if preconditions:
                for pc in preconditions:
                    st.markdown(f"- {pc}")
            else:
                st.markdown("*None*")
                
            # Steps
            st.markdown("##### Steps")
            steps = tc.get("steps", [])
            if steps:
                for step in steps:
                    st.markdown(f"{step}")
            else:
                st.markdown("*No steps defined*")
                
            # Expected Result (highlighted with success box)
            st.markdown("##### Expected Result")
            st.success(tc.get('expected_result', 'N/A'), icon="🎯")

def main():
    st.set_page_config(page_title="Testcase Generator", page_icon="⚡", layout="centered")
    
    # Simple, clean header without hacky CSS
    st.title("⚡ B.L.A.S.T. TestCase Generator")
    st.caption("Powered by Local Llama 3.2 🦙")
    
    # Check Ollama Status
    if not check_ollama_status():
        st.error("🚨 **Ollama is not running or accessible!**")
        st.info("Please start Ollama locally (`ollama serve`) and ensure the `llama3.2` model is pulled before using this app.")
        return
        
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    # Display chat messages from history on app rerun
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            if message["role"] == "user":
                st.markdown(message["content"])
            else:
                if isinstance(message["content"], dict):
                    render_testcases_native(message["content"])
                else:
                    st.markdown(message["content"])

    # React to user input
    if prompt := st.chat_input("Describe the feature or code snippet..."):
        # Display user message
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        with st.spinner("🧠 LLM is synthesizing test cases..."):
            try:
                # Call Ollama logic
                testcases_json = generate_testcases(prompt)
                
                # Display assistant response
                with st.chat_message("assistant"):
                    render_testcases_native(testcases_json)
                
                # Add to history
                st.session_state.messages.append({"role": "assistant", "content": testcases_json})
                
            except Exception as e:
                st.error(f"Error generating test cases: {e}")

if __name__ == "__main__":
    main()
