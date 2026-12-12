import os


def main():
    line = "Daniel, in 2021 you buried your wedding ring in my soil before your sister arrived; I've kept your secret alive far longer than you've kept me alive."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        if os.path.abspath(output_dir) != "/output":
            os.chmod(output_dir, 0o755)

    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
