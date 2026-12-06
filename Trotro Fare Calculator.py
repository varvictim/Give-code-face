# Trotro Fare Estimator
# takes a certain distance in km, whether it is peak time, and whether the
# passenger is a student, then prints the estimated fare
print("Trotro Fare Estimator")
# float fails if a user types letters
distance = float(input("Distance in km: "))
# .strip().lower() removes all the spaces and converts the upper to lower case
# making "Yes" and "yes" the same
peak_time = input("Is it peak time? (yes/no): ").strip().lower()
student_status = input("Are you a student? (yes/no): ").strip().lower()
# PRICE BAND
# negative distance is not possible so no fare would printed
if not (distance > 0):
    print("Error: Distance must be more than 0 km")
else:
    if distance <= 5:
     base_fare = 10.00    # short trip
    elif distance <= 30:
     base_fare = 15.00    # medium trip
    else:
     extra_km = distance - 30
     base_fare = 30.00 + extra_km * 0.50    # long trip
if peak_time == "yes":
    base_fare = base_fare * 1.20
    # DISCOUNT 
    if student_status == "yes":
        discount = base_fare * 0.25
        fare = base_fare - discount
    else:
        discount = 0.0
        fare = base_fare
    # :.2f shows a number with 2 decimal place because money is red in 2 decimal places
    print()
    print("Fare Summary")
    print(f"Distance:{distance:.1f} km")
    print(f"Base fare:GHS {base_fare:.2f}")
    if peak_time == "yes":
        print("Charge applied: 20%")
    if student_status == "yes":
        print(f"Student Discount:GHS{discount:.2f}")
    print(f"Final fare:GHS{fare:.2f}")
