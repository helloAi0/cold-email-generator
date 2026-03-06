import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from chains import Chain
from protfolio import Portfolio
from utils import clean_text
import os
os.environ["USER_AGENT"] = "Mozilla/5.0"

def create_streamlit_app(llm, portfolio, clean_text):
    st.title("📧 AI Cold Email Generator")
    url_input = st.text_input("Enter a URL:", value="")
    submit_button = st.button("Submit")

    if submit_button:
        try:
            #  Load data from the provided URL
            loader = WebBaseLoader([url_input])
            # Clean the scraped page content
            data = clean_text(loader.load().pop().page_content)
            
            # Initialize/Load the vector portfolio
            portfolio.load_portfolio()
            
            # Extract job listings using the LLM
            jobs = llm.extract_jobs(data)
            
            # Iterate through found jobs and generate emails
            for job in jobs:
                skills = job.get('skills', [])
                # Query relevant links from ChromaDB based on job skills
                links = portfolio.query_links(skills)
                # Generate the email using the 'Mohan' persona
                email = llm.write_mail(job, links)
                
                # Display the result in a code block for easy copying
                st.code(email, language='markdown')
                
        except Exception as e:
            st.error(f"An Error Occurred: {e}")

if __name__ == "__main__":
    chain = Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="📧")
    create_streamlit_app(chain, portfolio, clean_text)