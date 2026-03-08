
# AI Brand Tweet Generator

Simple tool to generate 10 on-brand tweets for any brand.

## How it works

1. User enters:
   - Brand name
   - Industry
   - Campaign objective
   - Product description
   - Target audience
   - Brand personality

2. AI performs two steps:
   - Brand voice analysis
   - Tweet generation

3. Output:
   - Brand voice summary
   - 10 tweets

## Run the tool

Install requirements:

pip install streamlit openai

Add your OpenAI API key as environment variable.

Run:

streamlit run app.py

## Files

- app.py → Simple Streamlit interface
- prompts.md → Prompt design
- example_outputs.md → Example outputs for Nike and Zomato
- approach_document.md → Short explanation for submission
