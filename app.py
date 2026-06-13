import streamlit as st
import google.generativeai as genai

# ---------------- CONFIG ----------------
st.set_page_config(
    page_title="Smart Interview Prep Assistant",
    layout="wide"
)

st.title("🤖 Smart Interview Prep Assistant")
st.caption("AI-powered Dynamic Interview Preparation using Gemini API")

# ---------------- GEMINI SETUP ----------------
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("models/gemini-flash-latest")

# ---------------- PROMPT BUILDER ----------------
def build_prompt(domain, difficulty, content_type):
    if content_type == "Interview Questions":
        return f"""
Generate {difficulty} level interview questions for the domain "{domain}".
Give 5 questions.
Keep it placement and interview oriented.
"""
    elif content_type == "Model Answers":
        return f"""
Generate {difficulty} level interview questions with detailed model answers
for the domain "{domain}".
Format clearly as:
Q1:
Answer:
"""
    elif content_type == "Coding Problems":
        return f"""
Generate {difficulty} level coding interview problems for the domain "{domain}".
Provide problem statements only.
"""
    elif content_type == "Quiz (MCQs)":
        return f"""
Generate {difficulty} level MCQ quiz for the domain "{domain}".
Give 5 questions.
Each question must have 4 options.
Mention correct answers at the end.
"""

# ---------------- AI GENERATION ----------------
def generate_content(prompt):
    response = model.generate_content(prompt)
    return response.text

# ---------------- SESSION STATE ----------------
if 'generated_content' not in st.session_state:
    st.session_state.generated_content = None
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

# ---------------- TWO PARTITION LAYOUT ----------------
col1, col2 = st.columns([1, 1])

# ============ LEFT PARTITION: User Input & Chat ============
with col1:
    st.subheader("📝 Configuration & Chat")
    
    # User Input Section
    domain = st.text_input(
        "Enter Domain / Subject Name",
        placeholder="e.g. Python, Java, Data Science, DevOps, CAT Quant"
    )

    difficulty = st.selectbox(
        "Select Difficulty Level",
        ["Easy", "Medium", "Hard"]
    )

    content_type = st.radio(
        "Choose Content Type",
        [
            "Interview Questions",
            "Model Answers",
            "Coding Problems",
            "Quiz (MCQs)"
        ]
    )
    
    # Generate Button
    if st.button("Generate Content 🚀", use_container_width=True):
        if domain.strip() == "":
            st.error("⚠ Please enter a domain name")
        else:
            with st.spinner("Generating using Gemini AI..."):
                prompt = build_prompt(domain, difficulty, content_type)
                output = generate_content(prompt)
                st.session_state.generated_content = output
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": f"Generated {content_type} for {domain} ({difficulty})"
                })
            st.success("✅ Content generated successfully!")
    
    st.divider()
    
    # Chat Section
    st.subheader("💬 Chat with AI")
    
    # Display chat history
    chat_container = st.container(height=300)
    with chat_container:
        for msg in st.session_state.chat_history:
            if msg["role"] == "user":
                st.chat_message("user").write(msg["content"])
            else:
                st.chat_message("assistant").write(msg["content"])
    
    # Chat input
    user_message = st.chat_input("Ask a follow-up question...")
    
    if user_message:
        st.session_state.chat_history.append({"role": "user", "content": user_message})
        
        with st.spinner("Thinking..."):
            # Context-aware chat
            chat_prompt = f"""
Previous context: {st.session_state.generated_content if st.session_state.generated_content else 'None'}
User question: {user_message}

Provide a helpful response related to {domain if domain else 'the topic'}.
"""
            chat_response = generate_content(chat_prompt)
            st.session_state.chat_history.append({"role": "assistant", "content": chat_response})
        
        st.rerun()

# ============ RIGHT PARTITION: Generated Content Display ============
with col2:
    st.subheader("📘 Generated Content")
    
    if st.session_state.generated_content:
        content_container = st.container(height=600, border=True)
        with content_container:
            st.markdown(st.session_state.generated_content)
        
        # Download button
        st.download_button(
            label="📥 Download Content",
            data=st.session_state.generated_content,
            file_name=f"{domain}_{content_type}_{difficulty}.txt",
            mime="text/plain",
            use_container_width=True
        )
    else:
        st.info("👈 Configure settings and click 'Generate Content' to see results here")

# ---------------- FOOTER ----------------
st.divider()
st.caption("Built with Streamlit + Google Gemini | Fully Dynamic Domain Support")