import argparse
import sys

from validator import validate_functions
from sanitizer import sanitize_source
from llm_client import generate_tests

ERROR_MESSAGE = "Error: This tool only generates unit tests for functions."


def read_input(args):
    if args.file:
        with open(args.file, "r", encoding="utf-8") as f:
            return f.read()

    if args.code:
        return args.code

    if not sys.stdin.isatty():
        return sys.stdin.read()

    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", type=str)
    parser.add_argument("--code", type=str)

    args = parser.parse_args()
    source = read_input(args)

    if not source:
        print(ERROR_MESSAGE)
        sys.exit(1)

    sanitized = sanitize_source(source)
    if not validate_functions(sanitized):
        print(ERROR_MESSAGE)
        sys.exit(1)

    try:
        tests = generate_tests(sanitized)
    except Exception as e:
        error_msg = str(e)      
        print(ERROR_MESSAGE)
        sys.exit(1)

    print(tests)

if __name__ == "__main__":
    main()