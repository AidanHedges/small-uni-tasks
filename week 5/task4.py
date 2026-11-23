# Your task is to write a pair of functions converting l/100km into mpg, and vice versa.
def convert_to_mpg(l_per_100km):
    mile_in_metre =  1609.344
    mile_in_km = mile_in_metre / 1000
    gallon_in_litre = 3.785411784
    l_per_1km = l_per_100km / 100
    l_per_mile = l_per_1km * mile_in_km
    gallon_per_mile = l_per_mile / gallon_in_litre
    mpg = 1 / gallon_per_mile
    return mpg

def convert_to_l_per_100km(mpg):
    mile_in_metre =  1609.344
    mile_in_km = mile_in_metre / 1000
    gallon_in_litre = 3.785411784
    gallon_per_mile = 1 / mpg
    l_per_mile = gallon_per_mile * gallon_in_litre
    l_per_1km = l_per_mile / mile_in_km
    l_per_100km = l_per_1km * 100
    
    return l_per_100km

loop = True

while loop:
    decision = input("Enter [1] to convert to MPG or [2] to convert to L/100km: ")

    if decision == "1":
        L_per_100km = float(input("Enter the value in L/100km: "))
        result = convert_to_mpg(L_per_100km)
        print(f"{L_per_100km} L/100km is equal to {result} MPG.")
        loop = False

    elif decision == "2":
        MPG = float(input("Enter the value in MPG: "))
        result = convert_to_l_per_100km(MPG)
        print(f"{MPG} MPG is equal to {result} L/100km.")
        loop = False

    else:
        print("Please enter either 1 or 2")