
weight = 0

print("Hi! welcome to this Daily Protein Calculator.")
what_weight = int(input("I'm going to ask for your weight but first, is your wight in [1] LBS or [2] KGS: "))

if what_weight == 2:
    kgs = float(input("What is your weight in KGS: "))
    weight = kgs * 2.205
    print(f"Your weight is {kgs} KGS. it will be {weight:.2f} for the calculation.")

else:
    weight = float(input("What is your weight in LBS: "))
    print(f"Your weight is {weight} LBS.")

daily_protein = weight / 2.2 * 1.6
    

print(weight)
print(f"Based on your weight of {weight:.2f} lbs, you should be eating {daily_protein:.0f} grams of protein a day.")
