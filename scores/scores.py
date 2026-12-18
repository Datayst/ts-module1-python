import csv
import statistics

with open('data.csv') as file:
    reader =csv.DictReader(file)
    scores = [int(row['score']) for row in reader]

    mean_score = statistics.mean(scores)
    print(f'Mean score: {mean_score}')

    median_score = statistics.median(scores)
    print(f'Median score: {median_score}')

    top_student =max(scores)
    print(f'Top student score: {top_student}')

    bottom_student = min(scores)
    print(f'Bottom student score: {bottom_student}')



