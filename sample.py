try:
    grade=float(input('Enter Total score: '))

    if grade < 0:
        print('Please enter a valid numerical score.')
    elif grade > 100:
        print('Please enter a valid numerical score.')
except ValueError:
    print('Enter a numerical grade')
    score = -1

if not grade == -1:
    if grade <= 100 and grade >= 90:
        print('Grade A')
    elif grade >= 80:
        print('Grade B')
    elif grade >= 70:
        print('Grade C')
    elif grade <= 70:
        print('Grade: Needs Improvement')

