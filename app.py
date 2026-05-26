import streamlit as st

st.markdown(
    """
    <style>

    .stApp {
        background-color: #0E1117;
        color: white;
    }

    h1 {
        color: #FF4B4B;
        text-align: center;
    }

    .stTextInput > div > div > input {
        background-color: #262730;
        color: white;
    }

    .stTextArea textarea {
        background-color: #262730;
        color: white;
    }

    .stButton > button {
        background-color: #FF4B4B;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 18px;
        border: none;
    }

    .stButton > button:hover {
        background-color: #ff2b2b;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# Page Configuration
st.set_page_config(
    page_title="AI Content Generator",
    page_icon="📝",
    layout="centered"
)

# Title
st.title("📝 AI Content Generator")

# Description
st.write(
    "Generate blogs, LinkedIn posts, and social media content in seconds."
)

# Topic Input
topic = st.text_input(
    "Enter your topic",
    placeholder="e.g. Future of AI in Healthcare"
)

# Keywords Input
keywords = st.text_area(
    "Keywords to include (Optional)",
    placeholder="e.g. machine learning, automation, diagnosis"
)

# Audience Input
audience = st.text_input(
    "Target audience (Optional)",
    placeholder="e.g. students, developers, founders"
)

# Divider
st.divider()

# Create Two Columns for Buttons
col1, col2 = st.columns(2)

# Generate Button
with col1:
    generate = st.button("🚀 Generate Content")

# Clear Button
with col2:
    clear = st.button("🗑 Clear")

# Clear Button Logic
if clear:

    st.rerun()

# Generate Content Logic
if generate:

    # Validation
    if topic == "":

        st.error("Please enter a topic")

    else:

        # Loading Spinner
        with st.spinner("Generating Content..."):

            # Dummy Generated Content
            generated_content = f"""
# {topic}

Artificial Intelligence is changing the world rapidly.

## Important Keywords
{keywords}

## Target Audience
{audience}

AI helps improve:
- Productivity
- Automation
- Decision Making
- Innovation

The future of AI looks very promising in healthcare,
education, software development, and business industries.
"""

        # Success Message
        st.success("Content Generated Successfully")

        # Show Generated Content
        st.markdown(generated_content)

        # Download Button
        st.download_button(
            label="📥 Download Content",
            data=generated_content,
            file_name="generated_content.txt",
            mime="text/plain"
        )

# Footer
st.markdown("[Visit Streamlit](https://streamlit.io)")