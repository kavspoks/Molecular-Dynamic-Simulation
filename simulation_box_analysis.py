import MDAnalysis as mda 

u =mda.Universe("ultimate_test_data.data", "equilibration1_trajectory.lammpstrj", format = "LAMMPSDUMP", dt = 0.005) #Common line. We use it to load in our data file and our trajectory file so as to analyse our simulation

total_frames = len(u.trajectory) #Setting up the variable equal to the number of frames that we have. frames are the snapshots in OVITO that is a part of the entire simulation.
print(total_frames)

volume_total1 = 0 #this signifies initializing the volume of the entire system. 

frames1 = [ts.frame for ts in u.trajectory]

for ts in u.trajectory:
    volume_total1 += u.dimensions[0]*u.dimensions[1]*u.dimensions[2] #this signifies addition of volume of the cube at every frame divided by number of frames to get volume across the frames. 

volume_avg1 = volume_total1 / len(frames1)
print(volume_avg1)
print(u.dimensions)
molecules = u.atoms.fragments
print(molecules)
by_type = u.select_atoms('id 1')
print(by_type)

