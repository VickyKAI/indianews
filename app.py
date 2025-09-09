import streamlit as st
import requests

st.set_page_config(page_title="India News App", layout="wide")

# 🔑 Load API key
API_KEY = st.secrets["api_keys"]["gnews"]
BASE_URL = "https://gnews.io/api/v4/top-headlines"

# Sidebar filters
st.sidebar.header("News Filters")
country = st.sidebar.selectbox("Select Country", ["in", "us", "gb", "au", "ca"])
category = st.sidebar.selectbox(
    "Select Category",
    ["general", "world", "nation", "business", "technology", "entertainment", "sports", "science", "health"]
)

# Fetch news function
def get_news(country, category):
    params = {
        "country": country,
        "topic": category,
        "lang": "en",
        "token": API_KEY
    }
    response = requests.get(BASE_URL, params=params)
    if response.status_code == 200:
        return response.json().get("articles", [])
    else:
        st.error("⚠️ Failed to fetch news. Check API key or quota.")
        return []

# Main app
st.title("📰 India News App (Powered by GNews)")

articles = get_news(country, category)

if articles:
    for article in articles:
        st.subheader(article["title"])
        st.write(article["description"])
        st.write(f"📰 Source: {article['source']['name']}")
        if article["image"]:
            st.image(article["image"], use_container_width=True)
        st.markdown(f"[Read more]({article['url']})")
        st.markdown("---")
else:
    st.warning("No news articles found.")
