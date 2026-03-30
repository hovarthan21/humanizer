import os

def humanize_text(text):
    prompt = f"""
Rewrite the following text to sound natural, human, and conversational.
Avoid AI-like patterns, repetition, and robotic tone.

Text:
{text}
"""
    # For now, just returning prompt (replace with API or Ollama later)
    return prompt


def process_files():
    folder = "content"

    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)

        if filename.endswith(".txt"):
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

            humanized = humanize_text(content)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(humanized)


if __name__ == "__main__":
    process_files()
