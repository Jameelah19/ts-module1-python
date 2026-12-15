import sys
import statistics
import csv

if len(sys.argv) != 2:
    sys.exit('Wrong Argument')


def main():
    students = []
    count = 0
    try:
        with open(sys.argv[1], 'r', newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                raw_name = row.get('name')
                raw_score = row.get('score')
                try:
                    name = raw_name.strip()
                    score = float(raw_score)
                    students.append({"name": name, "score": score, "grade": letter(score)})
                except(ValueError, TypeError, AttributeError):
                    print(f"Skipping {raw_name}: score '{raw_score}' is not a number")
                    continue
                count += 1
                
    except FileNotFoundError:
        sys.exit(f'{sys.argv[1]} Not Found')
    if not students:
        sys.exit("Error: No valid student scores found in csv file.")
        
    scores = [s['score'] for s in students]
    mean_score = statistics.mean(scores)
    median_score = statistics.median(scores)

    top_student = max(students, key=lambda s: s["score"])
    bottom_student = min(students, key=lambda s: s["score"])

    print(f"Count: {count}")
    print(f"Mean: {mean_score:.2f}")
    print(f"Median: {median_score:.2f}")
    print(f"Top student: {top_student['name']} ({top_student['score']})")
    print(f"Bottom student: {bottom_student['name']} ({bottom_student['score']})")
    
    ranked = sorted(students, key=lambda s: s["score"], reverse=True)
    with open('report.txt', "w") as report:
        for s in ranked:
            report.write(f"{s['name']}, {s['score']}, {s['grade']}\n")


        
def letter(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return "D"
    else:
        return "F"
        

if __name__ == "__main__":
    main()
                    