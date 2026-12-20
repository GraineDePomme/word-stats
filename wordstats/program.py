"""The program: python -m wordstats [options] FILE... (step 6)."""

import sys

from wordstats.commandline import parse_args
from wordstats.report import TOTAL, USAGE, format_report
from wordstats.textfiles import read_file
from wordstats.textstats import TextStats


def run(args: list[str]) -> int:
    """Runs the program with the command line's arguments (sys.argv without the program's name).

    Prints the reports with print(), and the error messages with print(..., file=sys.stderr).
    Returns the exit status: 0 when all went well, 1 when a file couldn't be read, 2 when the
    arguments were wrong.
    """
    # TODO: Step 6. Parse the arguments, read each file and print its report with format_report,
    #  then the total when two or more files were read. README.md, step 6, has the details.
    if not args:
        print("No arguments", file=sys.stderr)
        return 2

    try:
        options = parse_args(args)
    except ValueError as error:
        print(error, file=sys.stderr)
        return 2

    if options.show_help:
        print(USAGE, end="")
        return 0

    total_stats = TextStats(options.case_sensitive)
    readable_files = 0
    for file in options.files:
        try:
            stats = read_file(file, options.case_sensitive)
            readable_files += 1

            if readable_files > 1:
                print()

            print(format_report(file, stats, options.top, options.min_length), end="")

            total_stats.add_all(stats)

            if readable_files > 1:
                print()
                print(format_report(TOTAL, total_stats, options.top, options.min_length), end="")

        except FileNotFoundError as error:
            print(error, file=sys.stderr)
            continue

        except UnicodeDecodeError as error:
            print(file + error.reason, file=sys.stderr)
            continue

        except OSError as error:
            print(error, file=sys.stderr)
            continue


    if readable_files != len(options.files):
        return 1
    else:
        return 0