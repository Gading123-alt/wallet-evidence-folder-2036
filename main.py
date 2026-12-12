"""Your Wallet the Day After Payday: one honest line.

Antialgorithm note: the default line is "I was rich yesterday, now rent
and shoes emptied me." This entry avoids it: the wallet is not empty and
complaining, it has been demoted to a filing folder that guards the
receipt as evidence against its owner. One mechanism (demotion to
evidence folder), one consequence (it now protects the proof).
"""

import os

LINE = (
    "Yesterday: $2,400 and opinions. By 9 a.m. rent took $950, your "
    "sister's wedding envelope $200, the $180 shoes you called 'an "
    "investment.' Now I hold $6 and the receipt: evidence, filed "
    "against you."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
