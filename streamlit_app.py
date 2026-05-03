import streamlit as st
import json
from workflow import build_graph

st.set_page_config(page_title="Market Sentiment Analyzer", layout="wide")

st.title("📈 Real-Time Market Sentiment Analyzer")

company = st.text_input("Enter Company Name", placeholder="e.g., Tesla, Amazon, Google")

if st.button("Analyze"):
    if not company:
        st.warning("Please enter a company name")
    else:
        with st.spinner("Running analysis..."):
            graph = build_graph()

            result = graph.invoke({
                "company_name": company
            })

            output = result["final_output"]

        st.success("Analysis Complete")

        col1, col2, col3 = st.columns(3)

        col1.metric("Current Price", output["current_price"])
        col2.metric("7 Day Change", output["price_change_7d"])
        col3.metric("30 Day Change", output["price_change_30d"])

        st.divider()

        st.subheader("Sentiment Analysis")
        st.write(f"**Sentiment:** {output['sentiment']}")
        st.write(f"**Confidence:** {output['confidence_score']}")

        st.subheader("News Summary")
        st.write(output["news_summary"])

        st.subheader("Investment Recommendation")
        st.write(f"**{output['investment_recommendation']}**")
        st.write(output["recommendation_rationale"])

        with st.expander("View Full JSON Output"):
            st.json(output)