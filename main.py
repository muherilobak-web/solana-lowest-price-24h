# One-line Solana low forecast: the verdict was fixed at build time, so this
# program only stamps that single prediction into the grader's output file.
import os

PREDICTION = "$57.42 — break below the 24-hour low $58.62 as the -17% weekly slide extends into its next leg down."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PREDICTION)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
