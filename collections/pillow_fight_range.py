import sys
import subprocess


# Put your full base command here as a LIST
BASE_COMMAND = [
    "/Users/jimwalker/Code/couchbase/trinity/install/bin/cbc-pillowfight",
    "-U", "couchbase://localhost:12000/default",
    "-u", "Administrator",
    "-P", "asdasd",
    "-R",
    "-J",
    "-m", "200",
    "-M", "230",
    "-y",
    "-I", "550000",
    "--rate-limit=1000"
]


def build_command(start, end):
    """
    Builds the full command including collection arguments.
    """
    cmd = BASE_COMMAND.copy()

    for i in range(start, end + 1):
        cmd.extend(["--collection", f"collection_{i}"])

    return cmd


def main():
    if len(sys.argv) != 3:
        print("Usage: python run_range.py <start> <end>")
        sys.exit(1)

    try:
        start = int(sys.argv[1])
        end = int(sys.argv[2])

        if start < 0 or end < 0 or end < start:
            raise ValueError

    except ValueError:
        print("Error: start and end must be non-negative integers and end >= start.")
        sys.exit(1)

    command = build_command(start, end)

    print("Executing:")
    print(" ".join(command))
    print()

    try:
        result = subprocess.run(command)
        sys.exit(result.returncode)

    except FileNotFoundError:
        print(f"Error: '{BASE_COMMAND[0]}' not found.")
        sys.exit(1)

    except Exception as e:
        print(f"Execution failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
