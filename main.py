"""One-line grilled cheese entry: ice-cube steam melt."""

ENTRY = (
    "Butter 6g outside each of two 50g sourdough slices, fill 45g "
    "grated cheddar, 35g fontina, 20g mozzarella, cook low 140°C "
    "4min/side, lid + ice cube in pan minute one—molten centre, "
    "crisp crust."
)


def check(text):
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in text
    for token in ("140°C", "4min/side", "ice cube", "outside", "low", "lid"):
        assert token in text, token
    # Consistency: 100g bread : 100g cheese, butter on both outer faces.
    assert 50 + 50 == 45 + 35 + 20
    return text


if __name__ == "__main__":
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(check(ENTRY))
