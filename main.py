import os


RECIPE = """Homemade Baccarat Rouge 540 - Inspired-By Blend

Makes one 10 ml spray. Buy the oils from a fragrance-oil supplier: saffron and jasmine oils, amberwood and ambergris oils, fir balsam, cedarwood, ambroxan, oakmoss absolute, perfumer's alcohol, and a small amber glass spray bottle.

Blend, in order: 6 drops saffron oil and 4 drops jasmine oil. Add 8 drops amberwood oil and 4 drops ambergris oil. Then 6 drops fir balsam, 5 drops cedarwood, 5 drops ambroxan and 3 drops oakmoss absolute. Swirl gently after each group so top, heart and base meet in order. (Saffron is potent: rest an extra week if the first sniff is all spice.)

Dilute: top up with 8 ml perfumer's alcohol (about 20% oils). Cap and shake, then macerate 2 weeks in a cool dark cupboard, shaking daily. It has settled when the alcohol smell fades and the saffron-amber sweetness rounds out.

Wear: 1-2 sprays on wrists and neck; start with one, this blend is strong. Store upright away from heat and light, and use within 6 months."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
