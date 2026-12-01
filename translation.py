
"""
Ethiopian Ark AI — Multilingual Translation Module

Designed for 100+ language options.
Ancient and low-resource language translations require
specialist human verification.
"""

LANGUAGES = [
    "English", "Amharic", "Tigrinya", "Ge'ez",
    "Afaan Oromo", "Somali", "Afar", "Harari",
    "Sidama", "Wolaytta", "Gurage", "Hadiyya",
    "Kambaata", "Gamo", "Gedeo", "Saho",
    "Arabic", "Hebrew", "Biblical Hebrew", "Aramaic",
    "Syriac", "Greek", "Ancient Greek", "Latin", "Coptic",
    "French", "German", "Spanish", "Portuguese", "Italian",
    "Dutch", "Swedish", "Norwegian", "Danish", "Finnish",
    "Icelandic", "Irish", "Welsh", "Polish", "Czech",
    "Slovak", "Ukrainian", "Russian", "Bulgarian",
    "Romanian", "Hungarian", "Albanian", "Serbian",
    "Croatian", "Bosnian", "Greek (Modern)", "Turkish",
    "Persian", "Kurdish", "Pashto", "Urdu", "Hindi",
    "Bengali", "Punjabi", "Gujarati", "Marathi",
    "Tamil", "Telugu", "Kannada", "Malayalam",
    "Sinhala", "Nepali", "Sanskrit", "Chinese (Simplified)",
    "Chinese (Traditional)", "Japanese", "Korean",
    "Thai", "Vietnamese", "Indonesian", "Malay",
    "Filipino", "Burmese", "Khmer", "Lao", "Mongolian",
    "Swahili", "Hausa", "Yoruba", "Igbo", "Zulu",
    "Xhosa", "Afrikaans", "Kinyarwanda", "Kirundi",
    "Oromo", "Lingala", "Wolof", "Shona", "Sesotho",
    "Setswana", "Akan", "Ewe", "Fula", "Amharic (Latin transliteration)",
    "Luxembourgish", "Catalan", "Basque", "Galician",
    "Estonian", "Latvian", "Lithuanian", "Maltese",
    "Armenian", "Georgian", "Azerbaijani", "Uzbek",
    "Kazakh", "Tajik", "Kyrgyz", "Tibetan",
]

EXPERIMENTAL_LANGUAGES = {
    "Ge'ez", "Biblical Hebrew", "Aramaic", "Syriac",
    "Ancient Greek", "Latin", "Coptic", "Sanskrit",
}


def translate_text(client, text, source_language, target_language):
    """Translate text using the OpenAI Responses API."""

    if not text or not text.strip():
        raise ValueError("Please enter text to translate.")

    if source_language not in LANGUAGES:
        raise ValueError("Please select a supported source language.")

    if target_language not in LANGUAGES:
        raise ValueError("Please select a supported target language.")

    if source_language == target_language:
        raise ValueError("Please choose two different languages.")

    instructions = """
    You are the Ethiopian Ark AI Translation Assistant.

    Translate the user's text from the selected source language
    into the selected target language.

    Preserve the original meaning, names, dates and references.
    Do not invent missing text or pretend uncertain words are certain.
    If you cannot translate reliably, explain the limitation.
    Preserve religious and historical terminology carefully.
    Do not silently modernise ancient-language passages.

    Ancient and low-resource languages require special caution.
    If uncertain, clearly mark uncertain words and explanations.
    """

    instructions += """
Use natural, fluent grammar in the target language.
Avoid literal word-for-word translation.
Preserve the meaning and academic tone.

For Amharic, use standard Ethiopian grammar
and established religious terminology.
Translate Ark of the Covenant as የቃል ኪዳኑ ታቦት
when appropriate to the context.

For Tigrinya, use natural Tigrinya grammar.
Do not mix Amharic and Tigrinya vocabulary.

For Ge'ez, preserve classical grammar and
historical terminology. Mark uncertain readings.

Distinguish religious tradition from verified facts.
Review the translation for omissions, grammatical
errors and changes of meaning before answering.
Return the translation and any necessary uncertainty notes.
"""

    response = client.responses.create(
        model="gpt-6.2-sol",
        instructions=instructions,
        input=(
            f"Source language: {source_language}\n"
            f"Target language: {target_language}\n\n"
            f"Text to translate:\n{text}"
        ),
    )

    result = response.output_text

    if source_language in EXPERIMENTAL_LANGUAGES or \
       target_language in EXPERIMENTAL_LANGUAGES:
        result += (
            "\n\nRESEARCH NOTICE: This translation involves an "
            "ancient or specialist language. Please have it "
            "checked by a qualified language expert."
        )

    return result
