# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import csv

age  =[]
bmi = []
# I only need to know the relationship between age and bmi

#First we need to import the CSV file.

with open('insurance.csv') as csvfile:
    read = csv.DictReader(csvfile)
    for row in read:
        age.append(row["age"])
        bmi.append(row["bmi"])

#Find the average age and average bmi
avg_age = 0
avg_bmi = 0

for i in age:
    avg_age = avg_age + int(i)
for b in bmi:
    avg_bmi = avg_bmi + float(b)
avg_age = avg_age / len(age)
avg_bmi = avg_bmi / len(age)
print(avg_age)
print(avg_bmi)
#Figure out how many whose BMI are larger than 25.
bmi_above_25 = 0
for i in bmi:
    if float(i) >25:
        bmi_above_25 += 1
percentage_of_25 = bmi_above_25/len(bmi)*100
print(percentage_of_25)
print(bmi)




# See PyCharm help at https://www.jetbrains.com/help/pycharm/
