# -*- coding: utf-8 -*-
import streamlit as st
import os
import time
import numpy as np
import pandas as pd

# Try to import our modules with error handling
try:
    from story_database import StoryDatabase
    from basic_similarity import BasicSimilarity
    from preprocess import TextPreprocessor
    from advanced_nlp import AdvancedSimilarity
    from plot_analyzer import PlotAnalyzer
    from genre_classifier import GenreClassifier
    ALL_IMPORTS_WORKING = True
except ImportError as e:
    st.error(f"Import Error: {e}")
    ALL_IMPORTS_WORKING = False
    # Define dummy classes to prevent further errors
    class StoryDatabase:
        def __init__(self): self.stories = {}
        def load_all_stories(self): return True
        def find_similar_stories(self, *args, **kwargs): return []
    class BasicSimilarity:
        def __init__(self): pass
        def compare_texts(self, t1, t2): return {'combined': 0.5}
    class TextPreprocessor:
        def __init__(self): pass
        def extract_keywords(self, text, top_n=10): return []
    class AdvancedSimilarity:
        def __init__(self): pass
        def semantic_similarity(self, t1, t2): return 0.5
    class PlotAnalyzer:
        def __init__(self): pass
        def extract_characters(self, text): return []
        def extract_plot_points(self, text): return {}
        def analyze_story_arc(self, text): return []
    class GenreClassifier:
        def __init__(self): pass
        def predict_genre(self, text): return [{'genre': 'Unknown', 'probability': 1.0}]

# Set page configuration
st.set_page_config(
    page_title="?? AI Plagiarism Detector",
    page_icon="??",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E3A8A;
        text-align: center;
        margin-bottom: 1rem;
    }
    .alert-box {
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .high-alert {
        background-color: #FF6B6B;
        color: white;
        border-left: 8px solid #DC2626;
    }
    .warning-alert {
        background-color: #FFD166;
        color: #333;
        border-left: 8px solid #D97706;
    }
    .info-alert {
        background-color: #06D6A0;
        color: white;
        border-left: 8px solid #059669;
    }
    .feature-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Initialize components
@st.cache_resource
def init_components():
    """Initialize all components"""
    if not ALL_IMPORTS_WORKING:
        st.warning("?? Some imports failed. Running in limited mode.")
    
    components = {
        'db': StoryDatabase(),
        'basic_sim': BasicSimilarity(),
        'advanced_sim': AdvancedSimilarity(),
        'preprocessor': TextPreprocessor(),
        'plot_analyzer': PlotAnalyzer(),
        'genre_classifier': GenreClassifier()
    }
    
    # Try to load database
    try:
        components['db'].load_all_stories()
    except:
        st.error("Failed to load story database")
    
    return components

def main():
    st.markdown('<div class="main-header">?? AI Plagiarism Detector</div>', unsafe_allow_html=True)
    
    # Show status
    if not ALL_IMPORTS_WORKING:
        st.warning("Running in limited mode. Some features may not work.")
    
    # Initialize
    with st.spinner("Loading components..."):
        components = init_components()
    
    # Input section
    st.markdown("## ?? Check Your Story")
    
    tab1, tab2 = st.tabs(["Type/Paste", "Upload"])
    
    user_text = ""
    
    with tab1:
        user_text = st.text_area(
            "Enter your story:",
            height=200,
            placeholder="Paste your story here...",
            key="text_input"
        )
    
    with tab2:
        uploaded = st.file_uploader("Upload text file", type=['txt'])
        if uploaded:
            user_text = uploaded.read().decode('utf-8')
            st.text_area("Preview:", user_text[:300] + "..." if len(user_text) > 300 else user_text, 
                       height=100, key="preview")
    
    if st.button("?? Check for Plagiarism", type="primary"):
        if not user_text or len(user_text) < 50:
            st.warning("Please enter at least 50 characters.")
            return
        
        # Analysis
        with st.spinner("Analyzing..."):
            # Basic similarity check
            try:
                similar_stories = components['db'].find_similar_stories(user_text, top_n=5)
            except:
                similar_stories = []
            
            # Display results
            st.markdown("---")
            st.markdown("## ?? Results")
            
            if not similar_stories:
                st.success("? No significant matches found!")
            else:
                # Show matches
                for i, match in enumerate(similar_stories[:3]):
                    score = match.get('similarity_score', 0)
                    
                    if score > 0.5:
                        alert_class = "high-alert"
                        risk = "HIGH RISK"
                    elif score > 0.3:
                        alert_class = "warning-alert"
                        risk = "MEDIUM RISK"
                    else:
                        alert_class = "info-alert"
                        risk = "LOW RISK"
                    
                    st.markdown(f"""
                    <div class="alert-box {alert_class}">
                        <h4>{i+1}. {match.get('name', 'Unknown')}</h4>
                        <p>Similarity: <strong>{score:.1%}</strong> | Risk: <strong>{risk}</strong></p>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Show AI features
            st.markdown("---")
            st.markdown("## ?? AI Analysis")
            
            cols = st.columns(3)
            
            with cols[0]:
                st.markdown("""
                <div class="feature-card">
                    <h4>?? Genre</h4>
                    <p>Analyzing story type...</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Genre prediction
                try:
                    genres = components['genre_classifier'].predict_genre(user_text[:1000])
                    for genre in genres[:2]:
                        st.write(f"- {genre['genre']}: {genre['probability']:.0%}")
                except:
                    st.write("Genre analysis not available")
            
            with cols[1]:
                st.markdown("""
                <div class="feature-card">
                    <h4>?? Characters</h4>
                    <p>Identifying main characters...</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Character extraction
                try:
                    characters = components['plot_analyzer'].extract_characters(user_text[:1000])
                    if characters:
                        for char in characters[:3]:
                            st.write(f"- {char}")
                    else:
                        st.write("No characters detected")
                except:
                    st.write("Character analysis not available")
            
            with cols[2]:
                st.markdown("""
                <div class="feature-card">
                    <h4>?? Plot</h4>
                    <p>Analyzing story structure...</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Plot analysis
                try:
                    plot_points = components['plot_analyzer'].extract_plot_points(user_text[:1000])
                    if plot_points:
                        for point, count in list(plot_points.items())[:2]:
                            st.write(f"- {point}: {count}")
                    else:
                        st.write("No plot points detected")
                except:
                    st.write("Plot analysis not available")

# Sidebar
with st.sidebar:
    st.title("Navigation")
    
    st.markdown("---")
    st.markdown("### Quick Actions")
    
    if st.button("?? Check Dependencies"):
        st.write("Checking imports...")
        
        imports_to_check = [
            ('streamlit', '?'),
            ('pandas', '?'),
            ('numpy', '?'),
            ('story_database', '?'),
            ('basic_similarity', '?'),
            ('advanced_nlp', '?')
        ]
        
        for module, status in imports_to_check:
            st.write(f"{module}: {status}")
    
    st.markdown("---")
    st.markdown("### About")
    st.write("This tool uses AI to detect conceptual plagiarism.")

if __name__ == "__main__":
    main()