# ts-module1-python

Solutions to my module one assignment. Each program is a single file in this repository.

## Problems

| # | File | What it does |
|---|------|--------------|
| 01 | exercises/indoor.py | Asks for text and prints it back in lowercase. |
| 02 | exercises/tip.py | Asks for a meal cost and a tip percentage, then prints the tip. Uses `dollars_to_float` and `percent_to_float`. |
| 03 | exercises/bank.py | Reads a greeting and prints the amount owed: $0 if it starts with "hello", $20 if it starts with "h", otherwise $100. Ignores case and leading spaces. |
| 04 | exercises/coke.py | A drink costs 50. Accepts coins of 25, 10 and 5 until it is paid, printing the amount due after each coin, then the change owed. |
| 05 | exercises/fuel.py | Takes a fraction like 3/4 and prints the fuel level as a percent. Prints E for 1% or less and F for 99% or more. Handles `ValueError` and `ZeroDivisionError`. |
| 06 | exercises/lines.py | Counts the lines of code in a .py file given on the command line, skipping blank lines and comments. Exits with a message for wrong arguments or a missing file. |
| 07 | exercises/scores.py | Reads a CSV of names and scores with `csv.DictReader` and prints the mean, median, top student and bottom student using `statistics`. |
| 08 | Gradebook/gradebook.py | Reads a student CSV from the command line, skips rows with invalid scores (with a warning), assigns letter grades (A 90+, B 80+, C 70+, D 60+, F below), prints the class count, mean, median, highest and lowest, and writes `report.txt` sorted from highest score to lowest. |

## How to run

Run any program from the repository folder:

    python exercises/filename.py

Programs that take a file on the command line are run like this:

    python exercises/lines.py somefile.py
    python Gradebook/gradebook.py Gradebook/students.csv
