
import streamlit as st
import requests

st.set_page_config(page_title="Language Translation Tool")

st.title("🌍 Language Translation Tool")
st.write("Translate your text into different languages!")

languages = {
    "English": "en",
    "Tamil": "ta",
    "Hindi": "hi",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Japanese": "ja",
    "Malayalam": "ml",
    "Telugu": "te"
}

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "From Language",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "To Language",
        list(languages.keys()),
        index=1
    )

user_text = st.text_area("Enter your text:")

if st.button("Translate"):

    if not user_text.strip():
        st.warning("Please enter some text!")

    elif source == target:
        st.warning("Choose two different languages.")

    else:
        try:
            response = requests.get(
                "https://api.mymemory.translated.net/get",
                params={
                    "q": user_text,
                    "langpair": f"{languages[source]}|{languages[target]}"
                },
                timeout=20
            )

            data = response.json()

            if data.get("responseStatus") == 200:
                st.success("Translation completed!")
                st.subheader("Translated Text")

                translated_text = data["responseData"]["translatedText"]

                # Display translated text with copy option
                st.code(translated_text, language=None)

            else:
                st.error(
                    "Translation service is temporarily unavailable."
                )

        except Exception:
            st.error("Connection error. Please try again later.")
