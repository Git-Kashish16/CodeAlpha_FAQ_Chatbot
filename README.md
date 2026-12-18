# CodeAlpha_FAQ_Chatbot

An FAQ chatbot built for the **CodeAlpha AI Internship (Task 2)**. It answers questions about the internship by matching the user's question to the most similar FAQ.

## How it works
1. **FAQs** are stored in `faqs.json` (question + answer pairs).
2. **Preprocessing (NLTK):** lowercase, remove punctuation, tokenize, remove stopwords, lemmatize.
3. **Vectorization:** TF-IDF (unigrams + bigrams) via scikit-learn.
4. **Matching:** cosine similarity between the user query and every FAQ; the best match above a threshold is returned. Otherwise the bot suggests the 3 closest questions.
5. **UI:** Streamlit chat interface (`app.py`).

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Run in Google Colab
```python
!pip install -q streamlit nltk scikit-learn
from chatbot import FAQBot
bot = FAQBot("faqs.json")
print(bot.ask("what do interns get?"))
```

## Deploy free
Push this repo to GitHub, then create an app on [Streamlit Community Cloud](https://streamlit.io/cloud) pointing at `app.py`.

## Use your own topic
Replace the entries in `faqs.json` with any product or topic FAQs. No code changes needed.

## Files
| File | Purpose |
|---|---|
| `app.py` | Streamlit chat UI |
| `chatbot.py` | Preprocessing + TF-IDF + cosine similarity |
| `faqs.json` | FAQ dataset |
| `requirements.txt` | Dependencies |
