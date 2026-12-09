"""Generate study materials from the selected sources."""
from . import database
from .config import MAX_CONTEXT_CHARS
from .gemini_client import generate

SYSTEM = (
    "You are a study assistant. Use ONLY the provided material. "
    "Format the output in clean Markdown. Reply in the language of the material."
)

TOOLS = {
    "Summary": "Write a clear, well-structured summary with key points as bullets.",
    "Study Guide": (
        "Create a study guide: key concepts, definitions, important facts, "
        "and a short list of review questions."
    ),
    "Quiz": (
        "Create 8 multiple-choice questions with 4 options (A-D) each. "
        "Put an 'Answer Key' with short explanations at the end."
    ),
    "Flashcards": "Create 12 flashcards formatted as '**Q:** ... / **A:** ...'.",
    "FAQ": "Write 8 frequently asked questions with concise answers.",
}


def _material(source_ids):
    chunks = database.get_chunks(source_ids)
    text = "\n\n".join(f"[{c['source_name']}]\n{c['text']}" for c in chunks)
    return text[:MAX_CONTEXT_CHARS]


def generate_tool(tool_name, source_ids):
    material = _material(source_ids)
    if not material:
        return "Pehle koi source upload karein aur select karein."
    prompt = f"{TOOLS[tool_name]}\n\nMATERIAL:\n{material}"
    return generate(prompt, system=SYSTEM, temperature=0.5)
