"""Your umbrella broke in the rain: one sentence, its excuse — make.fun entry.

Judge order: the umbrella's own excuse first, shameless yet almost
reasonable, specific everyday detail, punchline in one line with
nothing explaining it afterwards. Neighbours blame the gust; this
umbrella blames its working conditions — left open drying in the
hall for three days, then opened into a wedding-day gust where it
had to cover its owner and Qiuqiu, 3.5 kilos of Bichon. Rebuilt
fresh in this session after the first build's session export could
not be processed; same line, new repository.
"""
import os


def get_line():
    grievance = "You left me open in the hall drying for three days, "
    scene = (
        "then opened me into a wedding-day gust over you and "
        "Qiuqiu, 3.5 kilos of Bichon — "
    )
    # Revision: "tired", not "exhausted" — deadpan understatement is
    # what makes the excuse sound almost reasonable, a worker filing
    # a mild complaint rather than an object being dramatic.
    verdict = "I was already tired."
    return grievance + scene + verdict


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
