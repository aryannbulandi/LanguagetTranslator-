import streamlit as st
from googletrans import Translator

# Title of the app
st.title("🌍 Language Translator")

# Text input
text_to_translate = st.text_area("Enter text to translate:")

# Languages dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Chinese (Simplified)": "zh-cn",
    "Japanese": "ja",
    "Korean": "ko",
}

# Dropdowns for source and target languages
source_language = st.selectbox("Source Language", list(languages.keys()), index=0)
target_language = st.selectbox("Target Language", list(languages.keys()), index=1)

# Translate button
if st.button("Translate"):
    if text_to_translate.strip() == "":
        st.warning("⚠️ Please enter some text to translate.")
    else:
        try:
            translator = Translator()
            translation = translator.translate(
                text_to_translate, 
                src=languages[source_language], 
                dest=languages[target_language]
            )
            st.success("✅ Translation:")
            st.write(translation.text)
        except Exception as e:
            st.error(f"❌ Error: {e}")
