matric = int(input("Enter your matric marks: "))
fsc = int(input("Enter your fsc marks: "))
ecat = int(input("Enter your ecat marks: "))

aggregate = (matric/1100)*17 + (fsc/1100)*50 + (ecat/400)*33

print("Your aggregate is:", aggregate)