"""飼い主が旅行中の猫が設定する不在通知の自動返信の一文。

飼い主がいない間、家の実権を握るのは猫である。
届いたメールは猫の検閲を受け、日向ぼっこの
邪魔になるものは容赦なく敷物の下に仕分けされる。
このプログラムは、その傲慢で愛らしい不在通知を
一行に凝縮し、200字以内と一行であることを
確かめてから書き出す。返信の再開条件が
おやつの供給再開である点が、猫らしい
優先順位の笑いどころになっている。
"""

from pathlib import Path

ENTRY = "Out of office: my human is on vacation, so I read your email, judged it less important than this sunbeam, and filed it under the rug until the treats resume."


def sunbeam_priority_label(text: str) -> str:
    """Return a label for what outranks the sender's email.

    The joke depends on a sunbeam outranking urgent
    mail in the cat's own triage system, so this
    helper names that priority when the sunbeam is
    mentioned in the line itself.
    """
    if "sunbeam" in text:
        return "sunbeam-outranks-email"
    return "priority-unlabelled"


def rug_filing_note(text: str = ENTRY) -> str:
    """Return where unworthy emails are filed by the cat.

    Filing a message under the rug is the cat's
    version of archiving, and this note records
    that filing destination in one short phrase.
    """
    if "under the rug" in text:
        return "filed-under-the-rug"
    return "filing-pending"


def fits_one_line(text: str = ENTRY) -> bool:
    """Return True when the auto-reply fits the gate.

    An out-of-office reply is read in one glance,
    so the check keeps it in a single line and
    inside the 200 character limit of the bounty.
    """
    return 1 <= len(text) <= 200 and "\n" not in text


def vacation_sitter_note() -> str:
    """Return who was left in charge while the human travels.

    No sitter was appointed in any formal sense, yet
    the cat has clearly promoted itself to acting
    manager of the inbox, and this note records
    that quiet promotion for the auto-reply.
    """
    return "The cat promoted itself to acting inbox manager."


def treats_resume_note() -> str:
    """Return the condition for replies to resume.

    The cat does not promise a date, only that
    normal service resumes when the treats do,
    and naming that condition keeps the reply
    honest about who is really in charge here.
    """
    return "Replies resume when the treats resume."


def main() -> None:
    assert "\n" not in ENTRY
    assert vacation_sitter_note().endswith("inbox manager.")
    assert treats_resume_note().startswith("Replies resume")
    assert sunbeam_priority_label(ENTRY) == "sunbeam-outranks-email"
    assert rug_filing_note() == "filed-under-the-rug"
    assert fits_one_line()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {sunbeam_priority_label(ENTRY)})")


if __name__ == "__main__":
    main()
