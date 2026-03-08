import streamlit as st
from groq import Groq

# Page settings
st.set_page_config(
    page_title="AI Brand Tweet Generator",
    page_icon="🐦",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.title {
    font-size:42px;
    font-weight:700;
}
.subtitle {
    color:gray;
    font-size:18px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="title">🐦 AI Brand Tweet Generator</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Generate 10 on-brand tweets based on brand voice</p>', unsafe_allow_html=True)

st.divider()

# Sidebar
st.sidebar.header("Brand Input")

brand = st.sidebar.text_input("Brand Name")

industry = st.sidebar.text_input("Industry")

objective = st.sidebar.selectbox(
    "Campaign Objective",
    ["Engagement","Promotion","Awareness"]
)

product = st.sidebar.text_area("Product Description")

audience = st.sidebar.text_input("Target Audience")

personality = st.sidebar.text_input(
    "Brand Personality",
    placeholder="funny, bold, premium, friendly"
)

tone = st.sidebar.selectbox(
    "Brand Tone",
    ["Auto Detect","Witty","Premium","Bold","Minimal","Educational"]
)

tweet_style = st.sidebar.selectbox(
    "Tweet Length Style",
    ["Short punchy","Balanced","Story style"]
)

st.sidebar.divider()

# Example loaders
if st.sidebar.button("Example: Nike"):
    brand = "Nike"
    industry = "Sportswear"
    product = "Athletic shoes and sports apparel"
    audience = "Young athletes"
    personality = "bold motivational"

if st.sidebar.button("Example: Zomato"):
    brand = "Zomato"
    industry = "Food Delivery"
    product = "Online food ordering platform"
    audience = "Urban millennials"
    personality = "funny witty"

generate = st.sidebar.button("🚀 Generate Tweets")

# Main logic
if generate:

    if brand == "" or product == "":
        st.warning("Please enter Brand Name and Product Description")
    else:

        client = Groq(
            api_key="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"
        )

        prompt = f"""
You are a professional social media strategist.

Brand Name: {brand}
Industry: {industry}
Campaign Objective: {objective}
Product Description: {product}
Target Audience: {audience}
Brand Personality: {personality}
Brand Tone: {tone}
Tweet Style: {tweet_style}

Step 1:
Analyze brand voice and summarize in 3-4 bullet points including:
- tone
- target audience
- themes
- writing style

Step 2:
Generate 10 tweets matching the brand voice.

Tweet Mix:
1-3 engaging
4-6 witty / meme
7-8 promotional
9-10 informative

Rules
- under 280 characters
- avoid repetition
- authentic brand voice
- add hashtags in some tweets

Return format:

Brand Voice Summary

Tweets
1.
2.
3.
...
10.
"""

        with st.spinner("Generating tweets..."):

            try:

                response = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=[{"role":"user","content":prompt}]
                )

                result = response.choices[0].message.content

            except Exception:
                st.error("Error generating tweets")
                st.stop()

        st.success("Tweets generated successfully")

        st.divider()

        # Show result
        st.subheader("Brand Voice Analysis & Generated Tweets")
        st.write(result)

        st.caption("AI Tweet Generator • Walnut Folks Assignment")