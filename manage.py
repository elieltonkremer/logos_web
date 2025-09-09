import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="Management script for logos_cdi.")
    parser.add_argument("command", help="The command to execute.")

    args = parser.parse_args(sys.argv[1:2])

    if args.command == "runserver":
        from logos_cdi.commands.runserver import run
        run()
    else:
        print(f"Unknown command: {args.command}")
        sys.exit(1)

if __name__ == "__main__":
    main()
