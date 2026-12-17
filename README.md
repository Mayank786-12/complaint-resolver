# Quick Commerce Complaint Resolver

An AI support workflow that reads customer complaints in English or Hinglish and suggests a refund, replacement, rejection or human review.

[Live demo](https://complaint-resolver-fqfgqfxbgbyxb73crnmnkz.streamlit.app/)

![Demo](<img width="1577" height="846" alt="image" src="https://github.com/user-attachments/assets/37df53b8-d0d2-4db8-afdf-65d19c187534" />


## How it works
Complaint → order check → LLM extracts issue and item → rules decide → policy retrieval (Chroma) → LLM writes reply

The LLM never decides refund amounts. Rules in code do.

## Tech stack
Python, Streamlit, Chroma, gpt-oss-20b on Groq

## Results
20/20 expected decisions on hand-written test cases using sample data.

## Run locally
1. `pip install -r requirements.txt`
2. Set `LLM_URL`, `LLM_KEY` and `LLM_MODEL`
3. `streamlit run app.py`
4. Test with `python evaluate.py`

## Limitations
Sample data, no real login, no duplicate-refund check, and no explicit multi-item handling.
