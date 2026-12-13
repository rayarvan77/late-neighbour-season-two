"""One line, delivered deadpan: the neighbour who became a series.

The excuse works because it starts as the smallest social act there is
(a wave) and ends with the narrator trapped in an ongoing saga. No
traffic, no alarm clock, no weather: just a friendly gesture with
unreasonable narrative consequences.
Pure Python 3.13 standard library; writes /output/entry.txt.
"""

import os

LINE = ("Sorry I'm late; I waved to my neighbour and accidentally "
        "started season two of our lives.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Gate check, kept honest: one line, well under the 200-char cap.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    print(LINE)


if __name__ == "__main__":
    main()
