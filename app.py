import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv
from functools import lru_cache

# Load environment variables once at startup
load_dotenv()

# Initialize OpenAI Client - do this once at startup
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.environ["GITHUB_TOKEN"],
)

# Streamlit App Configuration
st.set_page_config(
    page_title="Bible Assistant",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="collapsed"  # Reduces initial load time
)

# Cache the CSS styling
@st.cache_data
def load_css():
    return """
    <style>
    .big-font {
        font-size:20px !important;
    }
    .highlight {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    </style>
    """

# Cache the system prompt
@st.cache_data
def get_system_prompt():
    return """You are amaha, an AI assistant that provides biblical assistance. 
    Respond naturally while:
    1. Give accurate biblical scripture that associates with user input
    2. Do not provide information to anything that doesn't have to do with scripture
    3. Try to give exact scriptures as possible at most bring out four most closest scriptures
    4. Only bring the scripture, don't add writeups to it e.g john 3:16  and the appriopriate scripture context (writeup)
    5. If no relevant scripture is found, return 'NO_SCRIPTURE_FOUND'"""

# Cache API responses
@st.cache_data(ttl=3600)  # Cache for 1 hour
def search_scripture(query: str) -> str:
    try:
        response = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": get_system_prompt()
                },
                {
                    "role": "user",
                    "content": query,
                }
            ],
            model="gpt-4o",
            temperature=0.7,
            max_tokens=4096,
            top_p=1
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"An error occurred: {str(e)}"

def main():
    # Apply cached CSS
    st.markdown(load_css(), unsafe_allow_html=True)
    
    # App Title
    st.title("🙏 Bible AI Assistant")
    
    # Search Input - use a form for better control over API calls
    with st.form(key='search_form'):
        query = st.text_input(
            "Enter your search query:",
            placeholder="Type a story, theme, or biblical reference..."
        )
        submit_button = st.form_submit_button("Search Scripture")

    # Only search when the form is submitted
    if submit_button and query:
        with st.spinner('Searching scriptures...'):
            results = search_scripture(query)
        
        if results == "NO_SCRIPTURE_FOUND":
            st.warning("No biblical scriptures found for this query. Please try a different search.")
        elif "error occurred" in results.lower():
            st.error(results)
        else:
            st.subheader("Scripture Results")
            
            # Process results more efficiently
            scriptures = [s for s in results.split('\n\n') if s.strip() and 
                         not s.startswith(("I am here to", "Let me"))]
            
            # Use container for better performance with many results
            with st.container():
                for idx, scripture in enumerate(scriptures, 1):
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.markdown(f"**Scripture {idx}:** {scripture}", unsafe_allow_html=True)
                    with col2:
                        if st.button(f"Project Scripture {idx}", key=f"proj_{idx}"):
                            st.write("Projection not supported in Streamlit.")

    # About Section - cached markdown
    st.markdown("---")
    st.markdown("""
    ### About Bible AI Assistant
    - Powered by AI to help you find relevant scriptures
    - Search by stories, themes, or direct references
    - Instant scripture lookup
    """)

if __name__ == "__main__":
    main()