import os
# Thin Sunday liquidity can amplify a short-covering move after a flush.

ENTRY = "BTC closes Dec. 6 at $48,240: Friday's $41,541 flush liquidated $1.29B in longs; reclaiming $45,000 traps late shorts, and a 7.2% thin-Sunday covering squeeze ($45,000 × 1.072) lands there, below $53,500 realized price. Wrong under $44,800."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
