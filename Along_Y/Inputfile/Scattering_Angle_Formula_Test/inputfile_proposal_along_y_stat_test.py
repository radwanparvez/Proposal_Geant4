import sys
print(sys.version)
import proposal as pp
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tqdm import tqdm

from create_empty_arrays import *
from data_collection_from_points import *


# verbose mode of the compiler
pp.logging.set_loglevel(pp.logging.loglevel.debug)
# set the seed for random genrator
pp.RandomGenerator.get().set_seed(1234)
# save interpolation tables to /tmp folder
pp.InterpolationSettings.tables_path = "/tmp"

## Plot Style
plt.rcParams['figure.figsize'] = (8, 6)
plt.rcParams['font.size'] = 14
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['axes.labelsize'] = 16

# Particle definition, Medium, Energy cuts
MuMinus = pp.particle.MuMinusDef()

standard_rock_comp = pp.component.Component("standard", 10.98, 22.32, 1)
# Atomic Number Z=10.98, Atomic Weight A=22.32
Rock = pp.medium.Medium("standardrock", 136.4, -3.7738, 0.08301, 3.4120, 0.0492, 3.0549, 0, 2.650, [standard_rock_comp])
#Rock = pp.medium.StandardRock()

EnergyCuts = pp.EnergyCutSettings(np.inf, 0.0148, True)


## Parameters for crosssections
args_brems = {
    "parametrization": pp.parametrization.bremsstrahlung.KelnerKokoulinPetrukhin(True, MuMinus, Rock),
    "particle_def": MuMinus,
    "target": Rock,
    "interpolate": True,
    "cuts": EnergyCuts
}

args_epair = {
    "parametrization": pp.parametrization.pairproduction.KelnerKokoulinPetrukhin(True, MuMinus, Rock),
    "particle_def": MuMinus,
    "target": Rock,
    "interpolate": True,
    "cuts": EnergyCuts
}

args_ion = {
    "parametrization": pp.parametrization.ionization.BetheBlochRossi(EnergyCuts),
    "particle_def": MuMinus,
    "target": Rock,
    "interpolate": True,
    "cuts": EnergyCuts
}

args_photo = {
    "parametrization": pp.parametrization.photonuclear.AbramowiczLevinLevyMaor97(pp.parametrization.photonuclear.ShadowButkevichMikheyev()),
    "particle_def": MuMinus,
    "target": Rock,
    "interpolate": True,
    "cuts": EnergyCuts
}


# make crosssections
brems = pp.crosssection.make_crosssection(**args_brems)
epair = pp.crosssection.make_crosssection(**args_epair)
ion = pp.crosssection.make_crosssection(**args_ion)
photo = pp.crosssection.make_crosssection(**args_photo)


# Interaction_Types
inter_type_brems = pp.particle.Interaction_Type.brems
inter_type_epair = pp.particle.Interaction_Type.epair
inter_type_ion = pp.particle.Interaction_Type.ioniz
inter_type_photo = pp.particle.Interaction_Type.photonuclear
inter_type =[inter_type_brems, inter_type_epair, inter_type_ion, inter_type_photo]


# Multiple Scattering and Stochastic Deflection
multiple_scattering = pp.make_multiple_scattering("highlandintegral", MuMinus, Rock, [brems, epair, ion, photo], True)

stochastic_deflection = pp.make_default_stochastic_deflection(inter_type, MuMinus, Rock)


# Defining Utilities
collection = pp.PropagationUtilityCollection()
collection.displacement = pp.make_displacement([brems, epair, ion, photo], True)
collection.interaction = pp.make_interaction([brems, epair, ion, photo], True)
collection.time = pp.make_time([brems, epair, ion, photo], MuMinus, True)

collection.decay = pp.make_decay([brems, epair, ion, photo], MuMinus, True)
collection.cont_rand = pp.make_contrand([brems, epair, ion, photo], True)
collection.scattering = pp.scattering.ScatteringMultiplier(multiple_scattering, stochastic_deflection, 1, [(pp.particle.Interaction_Type.ioniz, 1.0), (pp.particle.Interaction_Type.brems, 1.0), (pp.particle.Interaction_Type.photonuclear, 1.0), (pp.particle.Interaction_Type.epair, 1.0)])


utility = pp.PropagationUtility(collection = collection)


## Defining geometry
geometry0 = pp.geometry.Box(pp.Cartesian3D(0,0,0), 1E8, 1E8, 1E8)
geometry0.hierarchy = 0
density_distr0 = pp.density_distribution.density_homogeneous(1.0)






glacial = pp.geometry.Box(pp.Cartesian3D(0,9485,0), 6440, 2220, 6440)
glacial.hierarchy = 0
density_distr_glacial = pp.density_distribution.density_homogeneous(2.29)

dolomite = pp.geometry.Box(pp.Cartesian3D(0,0,0), 6440, 16750, 6440)
dolomite.hierarchy = 0
density_distr_dolomite = pp.density_distribution.density_homogeneous(2.43)

# ndc = nd cavern
ndc = pp.geometry.Box(pp.Cartesian3D(0,0,0), 2330, 2330, 3220)
ndc.hierarchy = 0
density_distr_ndc = pp.density_distribution.density_homogeneous(1.0)

nd = pp.geometry.Box(pp.Cartesian3D(0,0,0), 390, 390, 1280)
nd.hierarchy = 0
density_distr_nd = pp.density_distribution.density_homogeneous(1.17)
## ND density 1.17 is from Matthew Strait ND Rock Simulation talk
## Taking NoVA rock density as 2.43 along z axis
## Taking NoVA rock-mud density as 2.40 along y axis


# Putting together our Propagator
prop = pp.Propagator(MuMinus, [(geometry1, utility, density_distr1), (geometry0, utility, density_distr0)])


# Defining initial State
init_state = pp.particle.ParticleState()
init_state.type = pp.particle.MuMinusDef().particle_type
init_state.energy = 7000 # initial energy in MeV
init_state.position = pp.Cartesian3D(0, 1E4, 500)
init_state.direction = pp.Cartesian3D(0, -1, 0)


# Number of particles, radian to degree converter
proposal_STATISTICS = int(10000)
rad_to_deg = 180/3.1416

# Arrays
proposal_entry_point_state_array = np.array([])
proposal_entry_point_None_state_array = np.array([])
proposal_entry_point_prop_dist = np.array([])
proposal_entry_point_energy_diff = np.array([])
proposal_entry_point_position_angle = np.array([])
proposal_entry_point_momentum_angle = np.array([])
proposal_entry_point_time_elapsed = np.array([])


proposal_exit_point_state_array = np.array([])
proposal_exit_point_None_state_array = np.array([])
proposal_exit_point_prop_dist = np.array([])
proposal_exit_point_energy_diff = np.array([])
proposal_exit_point_position_angle = np.array([])
proposal_exit_point_momentum_angle = np.array([])
proposal_exit_point_time_elapsed = np.array([])


proposal_final_point_state_array = np.array([])
proposal_final_point_None_state_array = np.array([])
proposal_final_point_prop_dist = np.array([])
proposal_final_point_energy_diff = np.array([])
proposal_final_point_position_angle = np.array([])
proposal_final_point_momentum_angle = np.array([])
proposal_final_point_time_elapsed = np.array([])



## Storing up the states in the respective array. We are interested in 2 situation, 1. exit point of geometry1, 2. final state
for i in tqdm(range(proposal_STATISTICS)):
    ## Propagated or Secondaries or Final State
    secondaries = prop.propagate(init_state)
    ## Store final states. -1 for final state
    final_point_state = secondaries.track()[-1]
    ## Particles that decayed before coming to stop may result None state.
    if(final_point_state == None):
        proposal_final_point_None_state_array = np.append(proposal_final_point_None_state_array, final_point_state)
    else:
        proposal_final_point_state_array = np.append(proposal_final_point_state_array, final_point_state)



    ## Store the entry_point states
    entry_point_state = secondaries.entry_point(geometry1)
    ## Particles that do not enter geometry1 is going to be 'None' object. We need to exclude them from the list.
    if(entry_point_state == None):
        proposal_entry_point_None_state_array = np.append(proposal_entry_point_None_state_array, entry_point_state)
    else:
        proposal_entry_point_state_array = np.append(proposal_entry_point_state_array, entry_point_state)


    ## Store the exit_point states
    exit_point_state = secondaries.exit_point(geometry1)
    ## Particles that do not exit geometry1 is going to be 'None' object. We need to exclude them from the list.
    if(exit_point_state == None):
        proposal_exit_point_None_state_array = np.append(proposal_exit_point_None_state_array, exit_point_state)
    else:
        proposal_exit_point_state_array = np.append(proposal_exit_point_state_array, exit_point_state)



## Storing the distance, energy, angles to proper array and file.
for i in proposal_entry_point_state_array:
    ## Propagated Distance
    proposal_ep_prop_dist = i.propagated_distance
    proposal_entry_point_prop_dist = np.append(proposal_entry_point_prop_dist, proposal_ep_prop_dist)


    ## Energy Difference
    proposal_ep_energy_diff = abs(i.energy - init_state.energy)/1000 # To convert MeV to GeV
    proposal_entry_point_energy_diff = np.append(proposal_entry_point_energy_diff, proposal_ep_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except. If the 'initial state position' is at the entry boundary of the geometry, then propagated distance will be 0.
    try:
        proposal_ep_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_ep_position_angle = 0
    #print("proposal_ep_position_angle ", proposal_ep_position_angle)

    proposal_entry_point_position_angle = np.append(proposal_entry_point_position_angle, proposal_ep_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the entry point direction with the initial point direction vector. And remember, direction vector is the normalized momentum vector.
    proposal_ep_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_entry_point_momentum_angle = np.append(proposal_entry_point_momentum_angle, proposal_ep_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_ep_time_elapsed = i.time
    proposal_entry_point_time_elapsed = np.append(proposal_entry_point_time_elapsed, proposal_ep_time_elapsed)



## Storing the distance, energy, angles to proper array.
for i in proposal_exit_point_state_array:
    ## Propagated Distance
    proposal_exp_prop_dist = i.propagated_distance
    proposal_exit_point_prop_dist = np.append(proposal_exit_point_prop_dist, proposal_exp_prop_dist)


    ## Energy Difference
    proposal_exp_energy_diff = abs(i.energy - init_state.energy)/1000 # To convert MeV to GeV
    proposal_exit_point_energy_diff = np.append(proposal_exit_point_energy_diff, proposal_exp_energy_diff) # To convert MeV to GeV


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_exp_position_angle = math.acos((i.position[1] - init_state.position[1]) / i.propagated_distance) * rad_to_deg
    except:
        proposal_exp_position_angle = 0

    proposal_exit_point_position_angle = np.append(proposal_exit_point_position_angle, proposal_exp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector. And remember, direction vector is normalized momentum vector.
    proposal_exp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_exit_point_momentum_angle = np.append(proposal_exit_point_momentum_angle, proposal_exp_momentum_angle)


    ## Time Elapsed to reach Exit Point
    proposal_exp_time_elapsed = i.time
    proposal_exit_point_time_elapsed = np.append(proposal_exit_point_time_elapsed, proposal_exp_time_elapsed)



for i in proposal_final_point_state_array:
    ## Propagated Distance
    proposal_fp_prop_dist = i.propagated_distance
    proposal_final_point_prop_dist = np.append(proposal_final_point_prop_dist, proposal_fp_prop_dist)


    ## Energy Difference
    proposal_fp_energy_diff = abs(i.energy - init_state.energy)/1000 # To convert MeV to GeV
    proposal_final_point_energy_diff = np.append(proposal_final_point_energy_diff, proposal_fp_energy_diff) # To convert MeV to GeV


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_fp_position_angle = math.acos((i.position[1] - init_state.position[1]) / i.propagated_distance) * rad_to_deg
    except:
        proposal_fp_position_angle = 0

    proposal_final_point_position_angle = np.append(proposal_final_point_position_angle, proposal_fp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector.  And remember, direction vector is normalized momentum vector.
    proposal_fp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_final_point_momentum_angle = np.append(proposal_final_point_momentum_angle, proposal_fp_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_fp_time_elapsed = i.time
    proposal_final_point_time_elapsed = np.append(proposal_final_point_time_elapsed, proposal_fp_time_elapsed)



## Printing out some important values.
print("Numer of Particles ", proposal_STATISTICS)
print("entry ", len(proposal_entry_point_state_array))
print("entry_None ", len(proposal_entry_point_None_state_array))
print("exit ", len(proposal_exit_point_state_array))
print("exit_None ", len(proposal_exit_point_None_state_array))
print("final ", len(proposal_final_point_state_array))
print("final_None ", len(proposal_final_point_None_state_array))



## In order to store the values in a file, we will create a text file. That file will be created using Pandas DataFrame feature. First we need to create a dictionary to hold the arrays.

data_dict = {
  "ep_prop_dist": proposal_entry_point_prop_dist,
  "ep_energy_diff": proposal_entry_point_energy_diff,
  "ep_position_angle": proposal_entry_point_position_angle,
  "ep_momentum_angle": proposal_entry_point_momentum_angle,
  "ep_time_elapsed": proposal_entry_point_time_elapsed,

  "exp_prop_dist": proposal_exit_point_prop_dist,
  "exp_energy_diff": proposal_exit_point_energy_diff,
  "exp_position_angle": proposal_exit_point_position_angle,
  "exp_momentum_angle": proposal_exit_point_momentum_angle,
  "exp_time_elapsed": proposal_exit_point_time_elapsed,

  "fp_prop_dist": proposal_final_point_prop_dist,
  "fp_energy_diff": proposal_final_point_energy_diff,
  "fp_position_angle": proposal_final_point_position_angle,
  "fp_momentum_angle": proposal_final_point_momentum_angle,
  "fp_time_elapsed": proposal_final_point_time_elapsed
  }

## Load data_dict into a DataFrame object df. keys and values are coming from data_dict.items(). This way, we can store different length array into a DataFrame. df is the DataFrame object.
df = pd.DataFrame({key:pd.Series(value) for key, value in data_dict.items() })
## Fill 0 in place of empty cells (NaN valued cells)
df.fillna(0, inplace = True)

# Resetting the number of columns to display
#pd.reset_option('display.max_columns')

# set max rows to none
pd.set_option("display.max_rows", None)

# set max columns to none
pd.set_option("display.max_columns", None)

# set width to 1000
pd.set_option('display.width', 1000)

#print(df)

## Creating a text file to write df
fhand = open("7GeV_inputfile_proposal_along_y_stat_test_data.txt", "w")
fhand.write(str(df))
fhand.close()



## If ticklabel_format is not 'False', default python histogram settings will be on.
#plt.ticklabel_format(useOffset=False)

"""
## Exit Point Plotting
plt.xlabel("Proposal_Exit_Point_Prop_Dist(cm)")
plt.hist(proposal_exit_point_prop_dist)
plt.show()

plt.xlabel("Proposal_Exit_Point_Energy_Diff(GeV)")
plt.hist(proposal_exit_point_energy_diff)
plt.show()

plt.xlabel("Proposal_Exit_Point_Position_Angle(Degree)")
plt.hist(proposal_exit_point_position_angle)
plt.show()

plt.xlabel("Proposal_Exit_Point_Momentum_Angle(Degree)")
plt.hist(proposal_exit_point_momentum_angle)
plt.show()
"""


"""
## Final State Plotting
plt.xlabel("Proposal_Final_Point_Prop_Dist(cm)")
#my_bins = np.linspace(500, 1000, 100)
#plt.xticks(np.arange(500, 1050, 50))
#plt.hist(proposal_final_point_prop_dist, bins = my_bins, edgecolor = "black")
plt.hist(proposal_final_point_prop_dist, bins = 50, edgecolor = "black")
plt.show()
"""


"""
plt.xlabel("Proposal_Final_Point_Energy_Diff(GeV)")
plt.hist(proposal_final_point_energy_diff, bins = 100, edgecolor = "black")
plt.show()

plt.xlabel("Proposal_Final_Point_Position_Angle(Degree)")
plt.hist(proposal_final_point_position_angle)
plt.show()

plt.xlabel("Proposal_Final_Point_Momentum_Angle(Degree)")
plt.hist(proposal_final_point_momentum_angle)
plt.show()
"""
