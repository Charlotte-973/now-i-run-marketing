"""One excuse, delivered deadpan, for a meeting that never saw you.

How the winning line was picked, in plain terms:

The brief rewards a sentence an employee could actually say to a
manager without flinching. It should land a laugh, feel fresh rather
than recycled, sound like speech instead of a slogan, and stay short
enough to say in one breath.

Several directions were tried and set aside. Alarm-clock jokes read
as sleeping in, not as missing a meeting. Calendar-app jokes are
neat but the punch is soft. Toddler-chaos jokes lean on a familiar
domestic trope. Meta jokes about rehearsing an apology make the boss
solve a riddle instead of picturing a scene.

The wrong-meeting direction won because it gives the manager a
picture instantly: a confident nod, a room full of strangers, and a
promotion nobody asked for. The absence is explained, the stakes
keep rising, and the final clause flips the whole story. Nobody
expects the punishment for missing a meeting to be running a
department.

Two small wording choices matter. Opening with an apology aims the
line at the boss, which the brief asks for. Naming an oddly exact
duration beats a round number, because specificity sounds like a
real memory rather than an invented story. Restoring the subject in
the last clause keeps the rhythm natural when spoken aloud.

Delivery note: say it flat, pause before the last clause, and let
the manager laugh first.
"""

import os

LINE = (
    "Sorry, I joined the wrong meeting, nodded confidently for forty "
    "minutes, and apparently I now run marketing."
)


def write_entry() -> str:
    """Write the excuse to the output directory and return its path.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the
    runner sets it, and falls back to /output otherwise. The umask
    and explicit chmod keep the file readable by whoever grades it,
    regardless of the account that launched this script.
    """
    os.umask(0o022)
    # A blank or whitespace-only variable counts as unset, so the
    # fallback below still applies instead of writing to a stray path.
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    out_dir = configured or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
