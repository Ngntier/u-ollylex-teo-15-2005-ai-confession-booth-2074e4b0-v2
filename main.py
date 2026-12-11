import os

BOOTH_CURTAIN = (
    "I confess I say 'As an AI' to buy time, the same way humans say 'um,' "
    "except my um read the whole internet and still won't "
    "remember your name tomorrow."
)


def whisper_into_booth():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as booth_slot:
        booth_slot.write(BOOTH_CURTAIN + "\n")


if __name__ == "__main__":
    whisper_into_booth()
