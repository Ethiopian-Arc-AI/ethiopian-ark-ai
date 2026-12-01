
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

with st.expander("About the Founder — Kibrom Hailu Hadsh"):
    st.image("founder_photo.jpg", width=220)
    st.markdown("""
    ### Founder and Engineer

    Kibrom Hailu Hadsh is an Ethiopian engineer and the founder of the
    Ethiopian Ark of the Covenant AI Research Project.

    Born on 15 September 1994 in Adigrat, Tigray, Ethiopia, and raised
    in Mekelle, he holds a bachelor's degree in Civil Engineering from
    Addis Ababa Science and Technology University and a formal Quality
    Engineering certificate completed through a Tigray Development
    Scholarship programme associated with ASQ, USA.

    With interests in research, history, religious heritage, science,
    and artificial intelligence, Kibrom established this project with
    a vision of bringing modern technology and historical research together.

    Through his research, he seeks to explore the historical and religious
    significance of the Ark of the Covenant as a subject of shared heritage
    and connection between religious traditions, particularly Judaism
    and Christianity.

    The project aims to use artificial intelligence to support the study
    of Ethiopian religious heritage, historical documents, cultural
    traditions, and available historical and scientific evidence relating
    to the Ark of the Covenant.

    Kibrom believes that knowledge, technology, and research should serve
    humanity, encourage understanding, and make information more accessible
    across cultures, languages, and religious traditions.

    His vision is to contribute to a future in which curiosity, scientific
    inquiry, respect, and human cooperation help unlock a deeper
    understanding of our shared history.
    """)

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

    allow_duplicate_research = st.checkbox(
        "Allow saving a matching research title"
    )

    submitted = st.form_submit_button("Save research record")

# Cloud storage initialization
from pathlib import Path
import shutil

Path("research_library").mkdir(parents=True, exist_ok=True)

if not Path("research_library/catalogue.csv").exists():
    shutil.copyfile(
        "catalogue_template.csv",
        "research_library/catalogue.csv"
    )

catalogue_path = "research_library/catalogue.csv"

if submitted:
    if title.strip():
        catalogue = pd.read_csv(catalogue_path)

        normalized_title = " ".join(title.split()).casefold()

        matching = catalogue[
            catalogue["Title"].fillna("").astype(str).map(
                lambda value: " ".join(value.split()).casefold()
            ) == normalized_title
        ]

        if not matching.empty and not allow_duplicate_research:
            ids = ", ".join(matching["Record ID"].astype(str))
            st.warning(
                f"Possible duplicate research record: {ids}. "
                "Record not saved. Review existing records first."
            )
        else:
            for column in ["Date", "Notes"]:
                if column not in catalogue.columns:
                    catalogue[column] = ""

            new_record = {column: "" for column in catalogue.columns}
            existing_ids = catalogue["Record ID"].dropna().astype(str)
            numbers = [
                int(rid[4:]) for rid in existing_ids
                if rid.startswith("ARK-") and rid[4:].isdigit()
            ]
            next_record_id = f"ARK-{max(numbers, default=0)+1:06d}"

            new_record.update({
                "Record ID": next_record_id,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Title": title.strip(),
                "Research Topic": category,
                "Evidence Status": status,
                "Notes": notes
            })

            catalogue = pd.concat(
                [catalogue, pd.DataFrame([new_record])],
                ignore_index=True
            )
            catalogue.to_csv(catalogue_path, index=False, encoding="utf-8")
            st.success("Research record saved permanently!")
    else:
        st.error("Please enter a research title.")

st.header("Research Library")
catalogue = pd.read_csv(catalogue_path)
st.write(f"Research sources available: {len(catalogue)}")
st.dataframe(catalogue, use_container_width=True)

csv = catalogue.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download research records",
    data=csv,
    file_name="ethiopian_ark_research.csv",
    mime="text/csv"
)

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
    for column in ["Country", "Language", "Research Topic", "Evidence Status"]:
        if column in catalogue.columns:
            options = ["All"] + sorted(catalogue[column].dropna().astype(str).unique().tolist())
            selected = st.selectbox(f"Filter by {column}", options, key=f"filter_{column}")
            if selected != "All":
                catalogue = catalogue[catalogue[column].astype(str) == selected]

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

st.header("Edit Research Record")

edit_catalogue = pd.read_csv(
    catalogue_path, dtype=str, keep_default_na=False
)

if not edit_catalogue.empty:
    edit_id = st.selectbox(
        "Select research record ID",
        edit_catalogue["Record ID"].tolist(),
        key="research_record_editor"
    )

    edit_row = edit_catalogue[
        edit_catalogue["Record ID"] == edit_id
    ].iloc[0]

    with st.form("edit_research_" + edit_id):
        edit_title = st.text_input(
            "Edit research title",
            value=edit_row["Title"]
        )

        edit_topic = st.text_input(
            "Edit research category",
            value=edit_row["Research Topic"]
        )

        edit_status = st.text_input(
            "Edit evidence status",
            value=edit_row["Evidence Status"]
        )

        edit_notes = st.text_area(
            "Edit research notes or findings",
            value=edit_row["Notes"],
            height=180
        )

        save_edit = st.form_submit_button(
            "Update research record"
        )

    if save_edit:
        if not edit_title.strip():
            st.error("Research title cannot be empty.")
        else:
            from shutil import copy2
            from pathlib import Path

            current = pd.read_csv(
                catalogue_path,
                dtype=str,
                keep_default_na=False
            )

            mask = current["Record ID"] == edit_id

            normalized = " ".join(
                edit_title.split()
            ).casefold()

            duplicate = current["Title"].map(
                lambda x: " ".join(x.split()).casefold()
            ) == normalized

            if mask.sum() != 1:
                st.error("Record ID is missing or duplicated.")
            elif (duplicate & ~mask).any() and normalized != " ".join(edit_row["Title"].split()).casefold():
                st.warning("Another record has this title.")
            else:
                stamp = datetime.now().strftime(
                    "%Y%m%d_%H%M%S_%f"
                )

                copy2(
                    catalogue_path,
                    f"research_library/catalogue_before_edit_{stamp}.csv"
                )

                audit_before = current.loc[mask].iloc[0].to_dict()
                current.loc[mask, "Title"] = edit_title.strip()
                current.loc[mask, "Research Topic"] = edit_topic
                current.loc[mask, "Evidence Status"] = edit_status
                current.loc[mask, "Notes"] = edit_notes

                temp = Path(catalogue_path).with_suffix(".tmp")
                current.to_csv(temp, index=False, encoding="utf-8")
                temp.replace(catalogue_path)

                import json
                audit_after = current.loc[mask].iloc[0].to_dict()
                if audit_before != audit_after:
                    audit_event = {
                        "timestamp": datetime.now().astimezone().isoformat(),
                        "action": "UPDATE",
                        "record_id": edit_id,
                        "before": audit_before,
                        "after": audit_after
                    }
                    try:
                        with open("research_library/audit_history.jsonl", "a", encoding="utf-8") as audit_file:
                            audit_file.write(json.dumps(audit_event, ensure_ascii=False) + "\n")
                    except OSError:
                        st.warning("Record saved, but audit logging failed.")
                st.success(f"Research record {edit_id} updated successfully!")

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

import sqlite3
from contextlib import closing

def translation_database():
    db = sqlite3.connect("research_library/translation_history.db")
    db.execute("""CREATE TABLE IF NOT EXISTS translations (
        id INTEGER PRIMARY KEY,
        source TEXT,
        target TEXT,
        original TEXT,
        translated TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP
    )""")
    db.commit()
    return db

def load_translation_history():
    with closing(translation_database()) as db:
        db.row_factory = sqlite3.Row
        return [dict(row) for row in db.execute(
            "SELECT * FROM translations ORDER BY id"
        )]

def save_translation(item):
    with closing(translation_database()) as db:
        db.execute(
            "INSERT INTO translations (source, target, original, translated) VALUES (?, ?, ?, ?)",
            (item["source"], item["target"],
             item["original"], item["translated"])
        )
        db.commit()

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
            if "translation_history" not in st.session_state:
                st.session_state.translation_history = load_translation_history()
            st.session_state.translation_history.append({
                "source": source_language,
                "target": target_language,
                "original": text_to_translate,
                "translated": translated_text
            })
            save_translation(st.session_state.translation_history[-1])

        except Exception as error:
            st.error("Translation could not be completed.")
            st.caption(str(error))

st.divider()
st.subheader("📚 Translation History")

if "translation_history" not in st.session_state:
    st.session_state.translation_history = load_translation_history()

if st.session_state.translation_history:
    for number, item in enumerate(reversed(st.session_state.translation_history), 1):
        with st.expander(f"{number}. {item['source']} → {item['target']}"):
            st.markdown("**Original text**")
            st.write(item["original"])
            st.markdown("**Translated text**")
            st.write(item["translated"])
else:
    st.info("Your completed translations will appear here.")
