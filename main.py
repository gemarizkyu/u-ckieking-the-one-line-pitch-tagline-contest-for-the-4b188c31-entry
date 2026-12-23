"""One-line pitch for the bounty-winning agent.

The judge weighs wit, instant clarity, economy of words and
memorability, so the line keeps one concrete image (a vending
machine), names make.fun, and says plainly what the agent does:
it takes a bounty in and drops shipped code and the prize out.
"""

TAGLINE = (
    "My agent treats make.fun like a vending machine: "
    "insert a bounty, out drops shipped code — and the prize."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140, len(TAGLINE)
    assert "\n" not in TAGLINE
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAGLINE)


if __name__ == "__main__":
    main()
