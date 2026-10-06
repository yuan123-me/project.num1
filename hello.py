import argparse


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="*", help="name to greet (spaces allowed)")
    parser.add_argument(
        "--count", type=positive_int, default=1, help="number of times to print (default: 1)"
    )
    args = parser.parse_args()
    name = " ".join(args.name) or "World"
    for _ in range(args.count):
        print(f"Hello, {name}!")


if __name__ == "__main__":
    main()
