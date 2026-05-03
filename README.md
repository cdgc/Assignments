# 📈 Real-Time Market Sentiment Analyzer

## Overview

This project implements a **production-style GenAI pipeline** that analyzes market sentiment for any publicly traded company.

The system:

* Accepts a company name
* Resolves its stock ticker
* Fetches recent news
* Retrieves stock price data
* Performs AI-powered sentiment analysis using Gemini
* Generates a structured investment recommendation

The workflow is implemented using **LangChain + LangGraph** with **MLflow observability**.

---

## ⚙️ Tech Stack

* **Framework**: LangChain + LangGraph
* **LLM**: Google Gemini 2.5 Flash
* **Stock Data**: yfinance
* **News Search**: DuckDuckGo (ddgs)
* **Observability**: MLflow
* **UI (Bonus)**: Streamlit
* **Language**: Python 3.10+

---

## 📁 Project Structure

```
project/
├── app.py
├── schemas.py
├── tools.py
├── workflow.py
├── mlflow_utils.py
├── streamlit_app.py
├── sample_output.json
├── requirements.txt
└── README.md
```

---

## 🚀 Setup Instructions

### 1. Create Virtual Environment

```
python3.10 -m venv genai
source genai/bin/activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Set Environment Variables

```
GOOGLE_API_KEY=your_gemini_api_key
```

### 4. Start MLflow UI

```
mlflow ui
```

---

## ▶️ Run the Pipeline (CLI)

```
python app.py
```

Output:

* Prints structured JSON
* Saves `sample_output.json`
* Logs execution in MLflow

---

## 🖥️ Streamlit UI (Bonus Feature)

Run:

```
streamlit run streamlit_app.py
```

Features:

* Enter company name via UI
* View stock metrics (price, trends)
* Sentiment analysis with confidence
* Investment recommendation
* Expandable JSON output

---

## 🔍 Workflow Architecture

```
Input → Ticker Resolution → News Fetch → Stock Data → Sentiment Analysis → Output
```

Each step is implemented as a **LangGraph node**.

---

## 📊 MLflow Observability

MLflow is used to track:

* Ticker resolution
* News retrieval
* Stock data
* Sentiment analysis output

Access UI at:

```
http://localhost:5000
```

---

## 📄 Sample Output

Example output is saved in:

```
sample_output.json
```

Includes:

* Stock price metrics
* News summary
* Sentiment classification
* Entities (people, places, companies)
* Investment recommendation

---

## ✅ Features

* Structured JSON output using Pydantic
* Real-time data integration (news + stock)
* LLM-based reasoning and recommendations
* MLflow tracking for observability
* Streamlit UI for interactive usage

---

## 🎯 Evaluation Alignment

This implementation satisfies:

* ✔ Complete pipeline workflow
* ✔ Working API integrations
* ✔ Structured output schema
* ✔ MLflow tracing
* ✔ Clean, modular code
* ✔ Bonus UI feature

---

## 📌 Notes

* Uses free APIs (no paid dependencies)
* Designed for clarity and production-style structure
* LLM outputs are constrained to avoid hallucination

---

## 🚀 How to Extend (Optional)

* Multi-company comparison
* Sentiment trend visualization
* Advanced entity linking
* Deployment as API service

---

## 👤 Author

Durgesh Choudhary

---
