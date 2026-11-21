
import streamlit as st
import pandas as pd
from translation import LANGUAGES, translate_text
from datetime import datetime

st.set_page_config(
    page_title="Ethiopian Ark Research",
    page_icon="📜",
    layout="wide"
)

st.title("Ethiopian Ark of the Covenant")
st.subheader("AI Research Project")

st.markdown("**Founder: Kibrom Hailu Hadsh**")

st.info(
    "A research platform for studying Ethiopian traditions, "
    "historical sources, and scientific evidence concerning "
    "the Ark of the Covenant."
)

st.warning(
    "This project distinguishes religious tradition, historical "
    "claims, scientific observations, and independently verified evidence."
)

st.header("Research Record")

with st.form("research_form"):
    title = st.text_input("Research title")

    category = st.selectbox(
        "Research category",
        [
            "Ethiopian Orthodox tradition",
            "Biblical text",
            "Historical source",
            "Archaeological evidence",
            "Scientific observation",
            "Open question"
        ]
    )

    status = st.selectbox(
        "Evidence status",
        [
            "Reported tradition",
            "Independently verified",
            "Disputed",
            "Unverified",
            "Hypothesis"
        ]
    )

    notes = st.text_area("Research notes or findings")

    submitted = st.form_submit_button("Save research record")

if "records" not in st.session_state:
    st.session_state.records = []

if submitted:
    if title.strip():
        st.session_state.records.append({
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Title": title,
            "Category": category,
            "Status": status,
            "Notes": notes
        })
        st.success("Research record saved!")
    else:
        st.error("Please enter a research title.")

st.header("Research Library")

if st.session_state.records:
    df = pd.DataFrame(st.session_state.records)
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download research records",
        data=csv,
        file_name="ethiopian_ark_research.csv",
        mime="text/csv"
    )
else:
    st.write("Your research library is ready. No records have been added yet.")

st.divider()
st.caption("Ethiopian Ark of the Covenant AI Research Project")
st.caption("Founder: Kibrom Hailu Hadsh")



st.header("Academic Research Catalogue")

catalogue_path = "research_library/catalogue.csv"

try:
    catalogue = pd.read_csv(catalogue_path)
    st.write(f"Research sources available: {len(catalogue)}")
    search_text = st.text_input("Search research catalogue")
    if search_text:
        mask = catalogue.astype(str).apply(lambda col: col.str.contains(search_text, case=False, na=False)).any(axis=1)
        catalogue = catalogue[mask]
    st.dataframe(catalogue, use_container_width=True)

    csv_download = catalogue.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download Academic Catalogue",
        data=csv_download,
        file_name="ethiopian_ark_catalogue.csv",
        mime="text/csv"
    )
except FileNotFoundError:
    st.info("The academic research catalogue has not been found.")

# --------------------------------------------------
# Ethiopian Ark AI Research Assistant
# --------------------------------------------------

st.divider()
st.header("Ask the Ethiopian Ark AI Research Assistant")

st.write(
    "Ask questions about Ethiopian traditions, historical "
    "sources, and academic research. The assistant distinguishes "
    "religious tradition from independently verified evidence."
)

try:
    from openai import OpenAI

    if "ark_chat_history" not in st.session_state:
        st.session_state.ark_chat_history = []

    for message in st.session_state.ark_chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input("Ask a research question...")

    if question:
        st.session_state.ark_chat_history.append(
            {"role": "user", "content": question}
        )

        with st.chat_message("user"):
            st.markdown(question)

        try:
            api_key = st.secrets["OPENAI_API_KEY"]
            client = OpenAI(api_key=api_key)

            try:
                research_catalogue = pd.read_csv(
                    "research_library/catalogue.csv"
                ).to_csv(index=False)
            except Exception:
                research_catalogue = "Catalogue unavailable."

            instructions = (
                "You are the Ethiopian Ark AI Research Assistant. "
                "Help users study Ethiopian Orthodox traditions, "
                "history, and academic research. Clearly distinguish "
                "religious tradition, historical scholarship, and "
                "independently verified archaeological evidence. "
                "Do not claim that the biblical Ark has been "
                "scientifically authenticated or independently "
                "examined. Do not invent references. Use the research "
                "catalogue below as reference metadata, not as proof "
                "that you have read the full publications. Explain "
                "uncertainty and answer respectfully.\n\n"
                "Research catalogue:\n" + research_catalogue
            )

            with st.chat_message("assistant"):
                with st.spinner("Researching your question..."):
                    response = client.responses.create(
                        model="gpt-4o-mini",
                        instructions=instructions,
                        input=st.session_state.ark_chat_history
                    )
                    answer = response.output_text
                    st.markdown(answer)

            st.session_state.ark_chat_history.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as error:
            st.error(
                "The AI assistant could not respond. "
                "Please check the connection and try again."
            )
            st.caption(str(error))

except Exception as error:
    st.error("The AI assistant could not be loaded.")
    st.caption(str(error))

st.divider()

st.header("🌍 Multilingual Translation Centre")

st.write(
    "Translate research materials, historical documents, "
    "and other texts between available languages."
)

source_language = st.selectbox(
    "Translate from:",
    LANGUAGES,
    index=LANGUAGES.index("English")
)

target_language = st.selectbox(
    "Translate into:",
    LANGUAGES,
    index=LANGUAGES.index("Amharic")
)

text_to_translate = st.text_area(
    "Enter your text:",
    height=180,
    placeholder="Type or paste your text here..."
)

if st.button("Translate Text"):
    if not text_to_translate.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            from openai import OpenAI

            translation_client = OpenAI(
                api_key=st.secrets["OPENAI_API_KEY"]
            )

            with st.spinner("Translating your text..."):
                translated_text = translate_text(
                    translation_client,
                    text_to_translate,
                    source_language,
                    target_language
                )

            st.subheader("Translation Result")
            st.write(translated_text)

        except Exception as error:
            st.error("Translation could not be completed.")
            st.caption(str(error))
