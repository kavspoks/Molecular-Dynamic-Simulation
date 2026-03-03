#Creating a sample lammps formatted data set for the first time. 

# DegreeOfPolymerization = 10                                 This is for a single chain
# NumberOfChains = 10 #number of molecules
# atoms = DegreeOfPolymerization * NumberOfChains
# bonds = atoms - 1 
# angles = bonds - 1 

# mass = 1

# charge = 0 


DegreeOfPolymerization = 10                                
NumberOfChains = 10 #number of molecules                   
atoms = DegreeOfPolymerization * NumberOfChains
bonds = atoms - NumberOfChains            #This is for multiple bonds.
angles = bonds - NumberOfChains           #This is for multiple angles. 

mass = 1

charge = 0 

filename = "ultimate_test_data.data"

with open(filename, "w") as datafile:
    datafile.write("# Header, generating 1000 atom polymer \n\n")

    datafile.write(f"{atoms} atoms \n")
    datafile.write (f"{bonds} bonds \n")
    datafile.write(f"{angles} angles\n\n")
    
    datafile.write("1 atom types \n")
    datafile.write("1 bond types \n")
    datafile.write("1 angle types \n\n")


AtomsCoordinate = []
atomcount = 0
for i in range(1, DegreeOfPolymerization+1):
    for j in range(1, DegreeOfPolymerization+1):
        for k in range(1, DegreeOfPolymerization+1):
            atomcount+=1
            if atomcount <= 100:
                AtomsCoordinate.append([i, j, k])
            
"""
a >= i and a >= g and a >= h
"""
print(len(AtomsCoordinate))
with open(filename, "a") as datafile:
    datafile.write(f"0 {DegreeOfPolymerization+1} xlo xhi\n") #xlo refers to lowest coordinate. we tell lammps that. xhi refers to the highest coordinate. we also tell lammps that 
    datafile.write(f"0 {DegreeOfPolymerization+1} ylo yhi\n")
    datafile.write(f"0 {DegreeOfPolymerization+1} zlo zhi \n \n")

    datafile.write("Masses \n\n")
    datafile.write(f"1 {mass} \n\n") #1 refers to atom type. mass refers to the mass(could be any number).


    datafile.write("\nAtoms\n\n")
    for i in range(atoms):
        datafile.write(f"{i+1} 1 1 {charge} {AtomsCoordinate[i][0]} {AtomsCoordinate[i][1]} {AtomsCoordinate[i][2]} \n") # there's 1 1 in last two rows because we're making a single polymer chain. Therefore, only the x coordinate changes. 
    

# for loop in range(NumberOfChains):
#     datafile.write("\nBonds \n\n")
#     for i in range(loop*DegreeOfPolymerization, (loop+1)*DegreeOfPolymerization):
#         datafile.write(f"{i+1} 1 {i+1} {i+2} \n") #first i is index. the second i is which atom. the third is which atom is the second i getting bonded to

bond_index = 0
with open(filename, 'a') as datafile:
    datafile.write("\nBonds\n\n")
    for i in range(1,atoms+1):
        if i % DegreeOfPolymerization != 0:
            bond_index += 1
            datafile.write(f"{bond_index} 1 {i} {i+1} \n")


angle_index = 0
with open(filename, 'a') as datafile:
    datafile.write("\nAngles\n\n")
    for i in range (1, atoms+1):
        if i%DegreeOfPolymerization != 0 and i%DegreeOfPolymerization != 9:
            angle_index += 1
            datafile.write(f"{angle_index} 1 {i} {i+1} {i+2}\n")    


            
