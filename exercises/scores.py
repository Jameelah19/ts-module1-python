import csv
import statistics
import sys


def main():
    students = []

    try:
        with open("stud.csv", mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    name = row["name"].strip()
                    score = float(row["score"])
                    students.append({"name": name, "score": score})
                except (ValueError, KeyError, TypeError):
                    # Skip rows with missing or non-numeric scores
                    continue
    except FileNotFoundError:
        sys.exit("Error: scores.csv not found.")

    if not students:
        sys.exit("Error: No valid student scores found in scores.csv.")

    # Extract scores for statistical calculations
    scores = [s["score"] for s in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)

    # Find top and bottom students based on score
    top_student = max(students, key=lambda s: s["score"])
    bottom_student = min(students, key=lambda s: s["score"])

    print(f"Mean: {mean_score:.2f}")
    print(f"Median: {median_score:.2f}")
    print(f"Top student: {top_student['name']} ({top_student['score']})")
    print(f"Bottom student: {bottom_student['name']} ({bottom_student['score']})")


if __name__ == "__main__":
    main()