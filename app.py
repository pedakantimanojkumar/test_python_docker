import sys
from datetime import datetime


USAGE = (
    "usage:\n"
    "  python app.py greet [name]\n"
    "  python app.py add a b\n"
    "  python app.py time\n"
)


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print(USAGE.strip())
        return 0

    cmd = args[0]

    if cmd == "greet":
        name = args[1] if len(args) > 1 else "Python"
        print(f"Hello, {name}!")
        return 0

    if cmd == "add":
        if len(args) < 3:
            print("usage: python app.py add a b")
            return 1
        print(float(args[1]) + float(args[2]))
        return 0

    if cmd == "time":
        print(datetime.now().isoformat(timespec="seconds"))
        return 0

    print("unknown command\n" + USAGE.strip())
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
