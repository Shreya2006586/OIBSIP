def bmi_calculator():
    try:
#TAKING INPUT FROM THE USER THEIR HEIGHT AND WEIGHT
        w=float(input("Enter your weight in kgs:"))
        h=float(input("Enter your height in meters:"))
        if w<0 or h<0 : # IT MEANS THAT HEIGHT AND WEIGHT SHOULD BE A POSITIVE NUMBER(AGE AND HEIGHT CANNOT BE NEGATIVE)
            print("Enter postive values of height and weight:")
            return
        bmi=w/(h*h) #Bmi formula to calculate bmi
        bmi=round(bmi,2) # rounding off the bmi value upto 2 decimals
        print(f"Your BMi is:{bmi}")
        if bmi<18:
            print(" You are underweight!,Try to include nutrient rich and healthy foods in your diet")
        elif 18 <=bmi<26 :
            print(" Your weight is normal!,Keep it up!,keep maintaining balanced deit")
        elif 26<=bmi<=30 :
            print(" You are overweight!,Avoid junk and oily food and maintain proper balanced diet and exercise regularly")
        elif bmi > 30 :
            print(" You are obese!!!,It's a good idea to consult a doctor and a profession deitisian and physical trainer")
    # if any user enters text which may cause errors hence using except ValueError
    except ValueError:
            print("Enter numbers only")
#calling function
bmi_calculator()


