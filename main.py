"""Overslept excuse: the cat took the shift, HR accepted her note."""

import os

SCENE = "At 7:00 I said 'five more minutes'; my cat took the shift, "
CONSEQUENCE = "sat on my chest until 9:12, and HR accepted her note."
ENTRY = SCENE + CONSEQUENCE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
