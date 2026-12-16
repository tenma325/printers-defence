"""プリンター本人の言い訳を、機械の側から書き直した記録。

印刷が止まると人はすぐ機械を疑うが、機械にも事情がある。
閉店間際の大量印刷、曖昧な指示、そして熱で溶ける部品。
このエントリーはプリンター自身の一人称の弁明として書いた。
詰まったのではなく、無理な注文に耐えきれなかったのだ、
という言い分を、短く、家族向けに、固有名詞なしで届ける。
プログラムは文字数と一行であること、禁止要素が無いことを
確かめてから /output/entry.txt に書き出す。
"""

from pathlib import Path

ENTRY = (
    "I did not jam on purpose: you sent me a 90-page document at 4:59, "
    "asked for just one copy, and expected a machine that melts plastic to stay calm."
)


def char_count(text: str) -> int:
    """Count the characters in the printer's defence line.

    Shortness is part of the joke and part of the judging:
    a defence that rambles loses the room, so the count is
    taken on the exact text that will be written out.
    """
    return len(text)


def defence_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the line's shape.

    The signature mixes the character count with the number
    of commas, so two drafts that differ in either pacing or
    size produce different labels at a glance.
    """
    return f"printer-{len(text)}c-{text.count(',')}commas"


def excuse_note() -> str:
    """Return a short note on whose voice the line uses.

    The whole entry depends on the printer speaking for
    itself in the first person, so this note pins that
    choice down: the machine pleads, the human is blamed.
    A defence written in the third person would sound like
    a manual, and manuals are never funny at 4:59 p.m.
    """
    return "First person, from the printer itself, at 4:59 p.m."


def main() -> None:
    # Verify the line is one short, clean, brand-free sentence of defence.
    count = char_count(ENTRY)
    assert count <= 200, count
    assert "\n" not in ENTRY
    assert ENTRY.startswith("I did not jam on purpose")
    assert "http" not in ENTRY and "www." not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({count} chars)")


if __name__ == "__main__":
    main()
