import streamlit as st
from transformers import pipeline

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="Python AI Teacher",
    page_icon="🤖",
    layout="centered"
)

# --------------------------------------------------
# TITLE
# --------------------------------------------------
st.title("🤖 Python Teacher AI")

st.write("Ask Python questions and learn easily.")

# --------------------------------------------------
# LOAD MODEL
# --------------------------------------------------
@st.cache_resource
def load_model():

    generator = pipeline(
        "text-generation",
        model="google/flan-t5-base"
    )

    return generator

# --------------------------------------------------
# LOAD AI
# --------------------------------------------------
with st.spinner("Loading AI Model..."):

    ai = load_model()

st.success("✅ AI Loaded Successfully")

# --------------------------------------------------
# INPUT
# --------------------------------------------------
question = st.text_area(
    "Ask Python Question"
)

# --------------------------------------------------
# GENERATE ANSWER
# --------------------------------------------------
if st.button("Generate Answer"):

    if question.strip() == "":

        st.warning("Please enter question")

    else:

        prompt = f"""
Explain this Python concept in simple English with examples.

Question:
{question}

Answer:
"""

        with st.spinner("Generating Answer..."):

            result = ai(
                prompt,
                max_length=200,
                do_sample=True
            )

            answer = result[0]["generated_text"]

            st.subheader("📘 AI Answer")

            st.write(answer)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.markdown("---")

st.write("🚀 Python Teacher AI")