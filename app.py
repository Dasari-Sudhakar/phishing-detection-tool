import streamlit as st
from detector.hybrid_detector import hybrid_detect

st.set_page_config(page_title="Phishing Detection Tool", page_icon="🔐")

st.title("🔐 Phishing Detection Tool")
st.write("Hybrid SOC-style detection using Rules + Machine Learning")

st.divider()

url = st.text_input("Enter URL to scan")

if st.button("Scan URL"):
    if not url:
        st.warning("Please enter a URL")
    else:
        result = hybrid_detect(url)

        st.subheader("Scan Results")

        st.write("**URL:**", result["url"])
        st.write("**Rule Score:**", result["rule_score"])
        st.write("**Rule Verdict:**", result["rule_verdict"])
        st.write("**ML Prediction:**", result["ml_prediction"])

        if "PHISHING" in result["final_verdict"]:
            st.error(f"Final Verdict: {result['final_verdict']}")
        elif "SUSPICIOUS" in result["final_verdict"]:
            st.warning(f"Final Verdict: {result['final_verdict']}")
        else:
            st.success(f"Final Verdict: {result['final_verdict']}")
