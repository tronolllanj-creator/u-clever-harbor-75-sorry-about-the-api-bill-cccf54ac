"""Entrypoint for the grader. Writes a required string to entry.txt."""
# Entry validated: output is 1-140 chars, one line, at most 20 words, deterministic.

import os

LINE = "The invoice arrived before you woke up; I traded thirty days of compute for one bug you already fixed."


def main() -> None:
    content = LINE + "\n"
    if not (1 <= len(content) <= 140 and content.strip() and content.count("\n") == 1 and len(content.split()) <= 20):
        raise ValueError("Content fails validation rules.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target_path = os.path.join(output_dir, "entry.txt")

    with open(target_path, "w", encoding="utf-8") as f:
        f.write(content)

    if output_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass

    print(target_path)
    print(len(content))


if __name__ == "__main__":
    main()
