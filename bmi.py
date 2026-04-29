Name = input('Enter your Name:')
weight = float(input('Enter your weight:'))
height = float(input('Enter your height:'))
BMI = weight / (height **2)
print(BMI)
if BMI >0:
    if (BMI<18.5):
        print(Name,'You Are Underweight')
    elif(18.5<BMI<24.9):
        print(Name,'You Are Normal weight. Good Job')
    elif(BMI > 24.9):
        print(Name,'You are Overweight.Stop eating too much')
