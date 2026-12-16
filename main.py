import os

TEXT = "Citrus-Mint over Cedar-Incense, 50 g\nTop: lemon oil 2.5 g, mint oil 0.5 g. Heart: grapefruit oil 2.0 g, ginger oil 1.0 g. Base: cedarwood oil 2.0 g, sandalwood oil 1.0 g, incense oil 1.0 g. Scent total 10.0 g; add 40.0 g perfumer's alcohol for 50.0 g at 20%.\nPut the alcohol in a dark glass bottle, add base, then heart, then top oils, and swirl. Cap, keep cool and dark 14 days, shake daily the first week, rest the second.\nPatch test: dab a drop on the inner elbow, wait 24 hours, and avoid use if redness or itching appears.\n"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
