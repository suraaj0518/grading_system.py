score = int(input("Score: "))
if 90 <= score <= 100:
    print("A grade")
elif 80 <= score < 90:
    print("B grade")
elif 70 <= score < 80:
    print("C grade")
elif 60 <= score < 70:
    print("D grade")
elif 50 <= score < 60:
    print("F grade")

else:
    print("Insert Grade between 1 to 100...")