# Word statistics on the command line

A small command-line program that reads text files and tells how many lines, words and characters they have, and which words come up most often. This project is based on the [word-stats](https://pythonarena.org/pro/word-stats/) project from [Python Arena](https://pythonarena.org/).

## Overview

The program runs from a terminal. You give it the names of one or more text files, and it prints a short report for each file. With two or more files, it also prints the total.

```text
$ python -m wordstats --top 3 samples/harbor.txt samples/lighthouse.txt
samples/harbor.txt
  lines: 7
  words: 72
  characters: 373
  different words: 52
  most frequent:
        12  the
         3  and
         3  boats

samples/lighthouse.txt
  lines: 7
  words: 62
  characters: 322
  different words: 45
  most frequent:
        10  the
         2  a
         2  and

total
  lines: 14
  words: 134
  characters: 695
  different words: 88
  most frequent:
        22  the
         5  and
         4  a
```

It understands these options, before, between or after the file names:

| Option | What it does |
| --- | --- |
| `--top N` | Show the N most frequent words (10 if you leave it out). |
| `--min-length N` | Leave words shorter than N characters out of the most frequent list (1 if you leave it out). Try `--min-length 4` to skip "the" and "and". |
| `--case-sensitive` | Count "Tide" and "tide" as different words. Without it, case doesn't matter. |
| `-h`, `--help` | Show a short help text. |

When something goes wrong, it says so: a wrong option prints a message and the help text, and a file that can't be read is reported while the other files are still counted.

```text
$ python -m wordstats --top three samples/harbor.txt
word-stats: --top needs a whole number, not three
Usage: python -m wordstats [options] FILE...
...
$ python -m wordstats notes.txt
word-stats: there's no file notes.txt
```

The program is split into small modules, so each part can be tested on its own:

| File | What it does | Who writes it |
| --- | --- | --- |
| [`wordstats/words.py`](wordstats/words.py) | Splits a line into words. | You (step 1) |
| [`wordstats/textstats.py`](wordstats/textstats.py) | The class `TextStats`: counts lines, characters and words, with a dictionary. | You (steps 2 and 3) |
| [`wordstats/textfiles.py`](wordstats/textfiles.py) | Reads a file into a `TextStats`. | You (step 4) |
| [`wordstats/commandline.py`](wordstats/commandline.py) | Turns the command line's arguments into `Options`. | You (step 5) |
| [`wordstats/program.py`](wordstats/program.py) | The program: puts the parts together. | You (step 6) |
| [`wordstats/report.py`](wordstats/report.py) | Turns statistics into the text above, and has the help text. | Given ready |
| [`wordstats/__main__.py`](wordstats/__main__.py) | Starts the program when you run `python -m wordstats`. | Given ready |

The tests are in [`tests/`](tests/), one file for each step.

### The project's folder

```text
word-stats/
  requirements.txt   what pip installs: pytest
  pytest.ini         pytest's settings: the tests are in tests/
  wordstats/         the program, a package: a folder of modules
  tests/             the tests, a file for each step
  samples/           two short text files to try the program on
  .github/           the workflow that runs the tests on GitHub
```

A **package** is a folder of modules with a file `__init__.py` in it. `from wordstats.words import split_words` imports the function `split_words` from the module `words.py` in the folder `wordstats`, and `python -m wordstats` runs the package's `__main__.py`. Both work when your terminal is in the project's folder, the one with `pytest.ini`.

## Run the tests

In the project's folder, with the virtual environment active:

```shell
python -m pytest
```

To run one step's tests only, name the test file, and to run one test, add `::` and its name:

```shell
python -m pytest tests/test_words.py
python -m pytest tests/test_words.py::test_keeps_the_case_as_it_is
```

`python -m pytest -x` stops at the first test that fails, and `python -m pytest -q` prints less. Your editor can run the tests too: VS Code's Testing panel (the flask icon) finds them once you choose pytest, and PyCharm shows a run button next to each test.

## Run the program

In the project's folder, with the virtual environment active, give the options and the files after `python -m wordstats`:

```shell
python -m wordstats samples/harbor.txt
python -m wordstats --top 5 --min-length 4 samples/harbor.txt samples/lighthouse.txt
python -m wordstats --help
```

`-m wordstats` tells Python to run the package `wordstats` (its `__main__.py`). The program needs nothing but Python itself, so it runs without the virtual environment too. On Windows, write the paths with `\` or `/`: both work.

The files must be UTF-8. A file saved in another encoding (an older Windows or Latin-1 file with accents) is reported as `isn't UTF-8 text`, or however your step 6 says it. Save the file as UTF-8 in your editor and try again.

