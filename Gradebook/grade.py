import csv
import statistics
import sys

def main():
    if len(sys.argv) !=2:
        print("Usage : python grade.py student.csv")
        return

    filename =sys.argv[1]

    try:
        students, scores, class_count =load_students(students.csv)
    except FileNotFoundError:
        print(f"Error:{filename} was not found.")   
        return

    if not scores:
        print("No valid student score were found.") 
        return

    results = calculate_statistics(scores)

    write_report =(students, class_count, results)

    print("Gradebook report generated successfully!")
    print(f"Total number of students: {class_count}")
    print(f"Mean score: {results['mean']}")
    print(f"Median score: {results['median']}")
    print(f"Report saved to report.txt")

if __name__ =="__main__" :

   

 def letter_grade(score):
    if score >= 90 :
        return "A" 
    elif score >= 80 :
        return  "B"
    elif score >= 70 :
        return "C"
    elif score >= 60 :
        return "D"
    else :
        return "F"
    
def load_students():
    students =[]
    scores =[]
    class_count = 0

    with open('student.csv', 'r') as file:
         reader = csv.DictReader(file)
         for row in reader:
            class_count += 1
       
            try:
              score = int(row['score'])
            except ValueError:
                print(f"warning: invalid score for {row['name']}, skipping.")
                continue

            scores.append(score)
            student = {
                    "name": row["name"],
                    "score": score,
                    "grade": letter_grade(score)
                 }
            students.append(student)
        

    return students, scores, class_count

def calculate_statistics(scores):
    if not scores:
         return None
    results = {
         "mean" : statistics.mean(scores),
         "median" : statistics.median(scores),
         "highest" : max(scores),
         "lowest" : min(scores)
    }
    return results

def write_report(students, class_count, results):
    sorted_students = sorted(
        students,
        key=lambda student : student ["score"],
        reverse=True

    )

    with open ("report.txt", "w") as report :
        report.write("GRADEBOOK REPORT\n")
        report.write("================\n")

        report.write("\nSTUDENT GRADES:\n")
        report.write("================\n")

        for students in sorted_students:
            report.write(
                f"{students['name']} -"
                f"{students['score']} -"
                f"{students['grade']}\n"
            )
main()           
            

        
            
   

    
    
