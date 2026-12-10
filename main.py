import os


ENTRY = """Baccarat Rouge 540 — Home Recipe (inspired-by)

Buy: aroma chemicals and absolutes from Perfumer's Apprentice or Creating Perfumes — saffron accord, jasmine absolute, cedramber, ambergris accord, ambroxan, fir balsam absolute, cedarwood oil, ethyl maltol, oakmoss absolute — plus perfumer's alcohol and a 10 ml amber glass bottle.

Concentrate, 10 ml (20 drops = 1 ml). Mix base first: cedarwood 40 drops, fir balsam 24, oakmoss 8. Then heart: amberwood 30, ambergris accord 24, ambroxan 16. Then top: jasmine 20, saffron accord 8, ethyl maltol 30. Stir after each stage. Total 200 drops = 10 ml.

Dilute to 15% EdP: 1.5 ml concentrate + 8.5 ml perfumer's alcohol = 10 ml. Shake well.

Macerate 4-6 weeks in a cool dark place, shaking once a week; test on a paper blotter.

Use: 2-3 sprays on pulse points, do not rub. Store in amber glass away from heat and light; keeps about 12 months. An original blend inspired by the public notes, not the commercial formula.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
