#import python package used for math 
import numpy as np 
#import python package for MD analysis 
import MDAnalysis as mda 

file_base='semiIPN_80seg_10conc_103chains_80mers'

def calculate_rdf(task_id, base_file, start, stop, state):
    u = mda.Universe(f"{file_base}.data", "swelling_trajectory.lammpstrj", format = "LAMMPSDUMP", dt=0.05)

    molecules = u.atoms.fragments #propery. All of these bonded continuously, so these are the part of molecules and so on. 
    chains = molecules[1:] #tellin it that we don't care about the first molecule in the system. The first one is the network. One really big poecules. We care about the stuff in pink and not the blue ones. 

    range_trj = u.trajectory[start:stop:1]
    
    file_name1 = f"{file_base}_per_chain_per_fame_{state}_conformations.txt"
    file_name2 = f"{file_base}_per_chain_averaged{state}_conformations.txt"

    with open(file_name1, "w") as file: 
        pass
    with open(file_name2, "w") as file: 
        pass 

    for chain in chains: #this loop is going to calculate the radius of gyration and end to end distance of the polymers. 
        Ree_sum = 0 
        Rg_sum = 0 
        Ree_avg = 0
        Rg_avg = 0 
        list1 = [] #some variables. we are gonna end of averaging over time. 
        list2 = []

        for ts in range_trj:
            com = np.mean(chain.positions, axis=0)
            distance = np.linalg.norm(chain.positions - com, axis = 1)
            Rg = np.sqrt(np.mean(distance**2))
            Rg_sum += Rg
            Ree = np.sqrt((chain.positions[-1][0] - chain.positions[0][0])**2 +
                          (chain.positions[-1][1] - chain.positions[0][1])**2 + #the first [ ] is choosing which atom. The second [ ] signifies the axes. 
                          (chain.positions[-1][2]-chain.positions[0][2])**2) #end to end distance
            
            Ree_sum += Ree
            list1.append(Ree)
            list2.append(Rg)

        with open(file_name1, "a") as file: 
            file.write(' '.join(map(str, list1)))
            file.write('\n')
            file.write(' '.join(map(str, list2)))
            file.write('\n')

        Ree_avg = Ree_sum / len(range_trj)   #taking average from the above. Making two lists. One of the files is the actual average we calculated, so thats file_name2. File_name1 is printing the array or the list that is used to calculate the average.
 
        Rg_avg = Rg_sum/len(range_trj) 
        with open(file_name2, 'a') as file: 
            file.write(f'{Ree_avg} {Rg_avg} \n')

calculate_rdf(1, file_base, 0, 2, 'swollen')


import matplotlib.pyplot as plt

data = np.loadtxt(f'{file_base}_per_chin_avearged_swollen_conformations.txt')

x= data[:,0] #First column for x 
y = data[:,1] #second column for y 

avg_ree = 0 
for i in range(len(x)):
    avg_ree += x[i]

print(f'Total Average: {avg_ree/len(x)}')

counts, bins, patches = plt.hist(x,bins=15, edgecolor = 'black')

plt.show()
