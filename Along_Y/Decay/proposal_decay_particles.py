import proposal as pp
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from tqdm import tqdm

# verbose mode of the compiler
pp.logging.set_loglevel(pp.logging.loglevel.debug)
# set the seed for random genrator
pp.RandomGenerator.get().set_seed(22)
# save interpolation tables to /tmp folder
#pp.InterpolationSettings.tables_path = "/tmp"

## Plot Style
plt.rcParams['figure.figsize'] = (8, 6)
plt.rcParams['font.size'] = 12
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['axes.labelsize'] = 14

# Particle definition, Medium, Energy cuts
MuMinus = pp.particle.MuMinusDef()
standard_rock_comp = pp.component.Component("standard", 11, 21.71, 1)
#standard_rock_comp = pp.component.Component("standard", 10.98, 22.32, 1) # Z=11, A=22
Rock = pp.medium.Medium("standardrock", 136.4, -3.7738, 0.08301, 3.4120, 0.0492, 3.0549, 0, 2.650, [standard_rock_comp])

#individual_rock_component = pp.component.Component("rock_comp", 10.978, 22.322, 1) # Z=11.2, A=22.2
#Rock = pp.medium.Medium("my_rock", 136.4, -3.7738, 0.08301, 3.4120, 0.0492, 3.0549, 0, 2.650, [individual_rock_component])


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

# Scattering
multiple_scatter = pp.make_multiple_scattering("highlandintegral", MuMinus, Rock, [brems, epair, ion, photo], True)

stochastic_deflect = pp.make_default_stochastic_deflection(inter_type, MuMinus, Rock)


# Defining Utilities
collection = pp.PropagationUtilityCollection()
collection.displacement = pp.make_displacement([brems, epair, ion, photo], True)
collection.interaction = pp.make_interaction([brems, epair, ion, photo], True)
collection.time = pp.make_time([brems, epair, ion, photo], MuMinus, True)

collection.scattering = pp.scattering.Scattering(multiple_scatter, stochastic_deflect)
collection.decay = pp.make_decay([brems, epair, ion, photo], MuMinus, True)
collection.cont_rand = pp.make_contrand([brems, epair, ion, photo], True)

utility = pp.PropagationUtility(collection = collection)


## Defining geometry
# Hierarchy of the geometry: For overlapping geometries, the geometry with the highest hierarchy will be used first. For overlapping Sector geometries with equal hierarchy, PROPOSAL will prefer the Sector that has been defined first.

geometry0 = pp.geometry.Box(pp.Cartesian3D(0,0,0), 1E8, 1E8, 1E8)
geometry0.hierarchy = 4
density_distr0 = pp.density_distribution.density_homogeneous(1.0)


glacial = pp.geometry.Box(pp.Cartesian3D(0,9485,0), 6440, 2220, 6440)
glacial.hierarchy = 3
density_distr_glacial = pp.density_distribution.density_homogeneous(2.41)

dolomite = pp.geometry.Box(pp.Cartesian3D(0,0,0), 6440, 16750, 6440)
dolomite.hierarchy = 2
density_distr_dolomite = pp.density_distribution.density_homogeneous(2.41)

# ndc = nd cavern
ndc = pp.geometry.Box(pp.Cartesian3D(0,0,0), 2330, 2330, 3220)
ndc.hierarchy = 1
density_distr_ndc = pp.density_distribution.density_homogeneous(1.0)

nd = pp.geometry.Box(pp.Cartesian3D(0,0,0), 390, 390, 1280)
nd.hierarchy = 0
density_distr_nd = pp.density_distribution.density_homogeneous(1.35)


"""
glacial = pp.geometry.Box(pp.Cartesian3D(0,15000,0), 2E4, 1E4, 2E4)
glacial.hierarchy = 3
density_distr_glacial = pp.density_distribution.density_homogeneous(2.33)

dolomite = pp.geometry.Box(pp.Cartesian3D(0,0,0), 2E4, 2E4, 2E4)
dolomite.hierarchy = 2
density_distr_dolomite = pp.density_distribution.density_homogeneous(2.33)

# ndc = nd cavern
ndc = pp.geometry.Box(pp.Cartesian3D(0,0,0), 1E4, 1E4, 1E4)
ndc.hierarchy = 1
density_distr_ndc = pp.density_distribution.density_homogeneous(1.0)

nd = pp.geometry.Box(pp.Cartesian3D(0,0,0), 0.5E4, 0.5E4, 0.5E4)
nd.hierarchy = 0
density_distr_nd = pp.density_distribution.density_homogeneous(1.35)
"""

### Important:
# The number of particle that exit Glacial should be same that enter Dolomite. But the number of particle that exit Dolomite is NOT same as the number of particle enter NDC. Because NDC is inside Dolomite, which is not the case for Glacial and Dolomite. One thing to make sure for Dolomite and NDC is to check whether the number of particle is that enter Dolomite should always be greater or equal to number of particle enter NDC. Becasue some particle may disperse (so doesn't enter NDC) and some may get stopped between the region of Dolomite entry to NDC entry. Similar check point for NDC and ND.


# Putting together our Propagator
prop = pp.Propagator(MuMinus, [(geometry0, utility, density_distr0), (glacial, utility, density_distr_glacial), (dolomite, utility, density_distr_dolomite), (ndc, utility, density_distr_ndc), (nd, utility, density_distr_nd)])


# Defining initial State
init_state = pp.particle.ParticleState()
init_state.type = pp.particle.MuMinusDef().particle_type
init_state.energy = 50E3 # initial energy in MeV
#init_state.position = pp.Cartesian3D(0, 20005, 0) #Outside Glacial
#init_state.position = pp.Cartesian3D(0, 15000, 0) #Inside Glacial
#init_state.position = pp.Cartesian3D(0, 8374, 0) #Inside Dolomite
init_state.position = pp.Cartesian3D(0, 9485, 0) #Inside Glacial
init_state.direction = pp.Cartesian3D(0, -1, 0)


# Number of particles, radian to degree converter
proposal_STATISTICS = int(1000)
rad_to_deg = 180/3.1416


for i in tqdm(range(proposal_STATISTICS)):
    # secondaries are the propagated object. Not to be confused with secondary particle generated from collision.
    secondaries = prop.propagate(init_state)
    decay_products = secondaries.decay_products()
    if len(decay_products) == 0:
        pass
    else:
        print()
        print("Particle has decayed: ")
        for j in range(len(decay_products)):
            print("Decay Product: ", decay_products[j].type)
            #print(decay_products[j])
            # Upon given position and direction, pp can tell what distance the particle need to propagate to hit the geometry.
            #print(ndc.distance_to_border(decay_products[j].position, decay_products[j].direction)[0])
            #print()
            #decay_secondaries = prop.propagate(decay_products[j])
            #final_state_of_decay_product = decay_secondaries.track()[-1]
            #print("Final State of Propagated Decay Product: ")
            #print(final_state_of_decay_product)
            #print()


#print()
#print(dir(secondaries))
#rint()
#print(dir(decay_products))
#print()
#print(dir(secondaries.geometry))



"""
## Arrays
# glacial Arrays
proposal_glacial_entry_point_state_array = np.array([])
proposal_glacial_entry_point_None_state_array = np.array([])
proposal_glacial_entry_point_prop_dist = np.array([])
proposal_glacial_entry_point_energy_diff = np.array([])
proposal_glacial_entry_point_position_angle = np.array([])
proposal_glacial_entry_point_momentum_angle = np.array([])
proposal_glacial_entry_point_time_elapsed = np.array([])

proposal_glacial_exit_point_state_array = np.array([])
proposal_glacial_exit_point_None_state_array = np.array([])
proposal_glacial_exit_point_prop_dist = np.array([])
proposal_glacial_exit_point_energy_diff = np.array([])
proposal_glacial_exit_point_position_angle = np.array([])
proposal_glacial_exit_point_momentum_angle = np.array([])
proposal_glacial_exit_point_time_elapsed = np.array([])

# dolomite Arrays
proposal_dolomite_entry_point_state_array = np.array([])
proposal_dolomite_entry_point_None_state_array = np.array([])
proposal_dolomite_entry_point_prop_dist = np.array([])
proposal_dolomite_entry_point_energy_diff = np.array([])
proposal_dolomite_entry_point_position_angle = np.array([])
proposal_dolomite_entry_point_momentum_angle = np.array([])
proposal_dolomite_entry_point_time_elapsed = np.array([])

proposal_dolomite_exit_point_state_array = np.array([])
proposal_dolomite_exit_point_None_state_array = np.array([])
proposal_dolomite_exit_point_prop_dist = np.array([])
proposal_dolomite_exit_point_energy_diff = np.array([])
proposal_dolomite_exit_point_position_angle = np.array([])
proposal_dolomite_exit_point_momentum_angle = np.array([])
proposal_dolomite_exit_point_time_elapsed = np.array([])

# ndc Arrays
proposal_ndc_entry_point_state_array = np.array([])
proposal_ndc_entry_point_None_state_array = np.array([])
proposal_ndc_entry_point_prop_dist = np.array([])
proposal_ndc_entry_point_energy_diff = np.array([])
proposal_ndc_entry_point_position_angle = np.array([])
proposal_ndc_entry_point_momentum_angle = np.array([])
proposal_ndc_entry_point_time_elapsed = np.array([])

proposal_ndc_exit_point_state_array = np.array([])
proposal_ndc_exit_point_None_state_array = np.array([])
proposal_ndc_exit_point_prop_dist = np.array([])
proposal_ndc_exit_point_energy_diff = np.array([])
proposal_ndc_exit_point_position_angle = np.array([])
proposal_ndc_exit_point_momentum_angle = np.array([])
proposal_ndc_exit_point_time_elapsed = np.array([])

# nd Arrays
proposal_nd_entry_point_state_array = np.array([])
proposal_nd_entry_point_None_state_array = np.array([])
proposal_nd_entry_point_prop_dist = np.array([])
proposal_nd_entry_point_energy_diff = np.array([])
proposal_nd_entry_point_position_angle = np.array([])
proposal_nd_entry_point_momentum_angle = np.array([])
proposal_nd_entry_point_time_elapsed = np.array([])

proposal_nd_exit_point_state_array = np.array([])
proposal_nd_exit_point_None_state_array = np.array([])
proposal_nd_exit_point_prop_dist = np.array([])
proposal_nd_exit_point_energy_diff = np.array([])
proposal_nd_exit_point_position_angle = np.array([])
proposal_nd_exit_point_momentum_angle = np.array([])
proposal_nd_exit_point_time_elapsed = np.array([])

# final point Arrays
proposal_final_point_state_array = np.array([])
proposal_final_point_None_state_array = np.array([])
proposal_final_point_prop_dist = np.array([])
proposal_final_point_energy_diff = np.array([])
proposal_final_point_position_angle = np.array([])
proposal_final_point_momentum_angle = np.array([])
proposal_final_point_time_elapsed = np.array([])




## Storing up the states in the respective array.
for i in tqdm(range(proposal_STATISTICS)):
    ## Propagated or Secondaries or Final State
    secondaries = prop.propagate(init_state)
    ## Store final point states. -1 for final state
    final_point_state = secondaries.track()[-1]
    ## Particles that decayed before coming to stop may result None state.
    if(final_point_state == None):
        proposal_final_point_None_state_array = np.append(proposal_final_point_None_state_array, final_point_state)
    else:
        proposal_final_point_state_array = np.append(proposal_final_point_state_array, final_point_state)


    ## Store the glacial entry_point states
    glacial_entry_point_state = secondaries.entry_point(glacial)
    #print(glacial_entry_point_state)
    ## Particles that do not enter glacial is going to be 'None' object. We need to exclude them from the list.
    if(glacial_entry_point_state == None):
        proposal_glacial_entry_point_None_state_array = np.append(proposal_glacial_entry_point_None_state_array, glacial_entry_point_state)
    else:
        proposal_glacial_entry_point_state_array = np.append(proposal_glacial_entry_point_state_array, glacial_entry_point_state)


    ## Store the glacial exit_point states
    glacial_exit_point_state = secondaries.exit_point(glacial)
    ## Particles that do not exit glacial is going to be 'None' object. We need to exclude them from the list.
    if(glacial_exit_point_state == None):
        proposal_glacial_exit_point_None_state_array = np.append(proposal_glacial_exit_point_None_state_array, glacial_exit_point_state)
    else:
        proposal_glacial_exit_point_state_array = np.append(proposal_glacial_exit_point_state_array, glacial_exit_point_state)



    ## Store the dolomite entry_point states
    dolomite_entry_point_state = secondaries.entry_point(dolomite)
    ## Particles that do not enter dolomite is going to be 'None' object. We need to exclude them from the list.
    if(dolomite_entry_point_state == None):
        proposal_dolomite_entry_point_None_state_array = np.append(proposal_dolomite_entry_point_None_state_array, dolomite_entry_point_state)
    else:
        proposal_dolomite_entry_point_state_array = np.append(proposal_dolomite_entry_point_state_array, dolomite_entry_point_state)


    ## Store the dolomite exit_point states
    dolomite_exit_point_state = secondaries.exit_point(dolomite)
    ## Particles that do not exit dolomite is going to be 'None' object. We need to exclude them from the list.
    if(dolomite_exit_point_state == None):
        proposal_dolomite_exit_point_None_state_array = np.append(proposal_dolomite_exit_point_None_state_array, dolomite_exit_point_state)
    else:
        proposal_dolomite_exit_point_state_array = np.append(proposal_dolomite_exit_point_state_array, dolomite_exit_point_state)



    ## Store the ndc entry_point states
    ndc_entry_point_state = secondaries.entry_point(ndc)
    ## Particles that do not enter ndc is going to be 'None' object. We need to exclude them from the list.
    if(ndc_entry_point_state == None):
        proposal_ndc_entry_point_None_state_array = np.append(proposal_ndc_entry_point_None_state_array, ndc_entry_point_state)
    else:
        proposal_ndc_entry_point_state_array = np.append(proposal_ndc_entry_point_state_array, ndc_entry_point_state)


    ## Store the ndc exit_point states
    ndc_exit_point_state = secondaries.exit_point(ndc)
    ## Particles that do not exit ndc is going to be 'None' object. We need to exclude them from the list.
    if(ndc_exit_point_state == None):
        proposal_ndc_exit_point_None_state_array = np.append(proposal_ndc_exit_point_None_state_array, ndc_exit_point_state)
    else:
        proposal_ndc_exit_point_state_array = np.append(proposal_ndc_exit_point_state_array, ndc_exit_point_state)



    ## Store the nd entry_point states
    nd_entry_point_state = secondaries.entry_point(nd)
    ## Particles that do not enter nd is going to be 'None' object. We need to exclude them from the list.
    if(nd_entry_point_state == None):
        proposal_nd_entry_point_None_state_array = np.append(proposal_nd_entry_point_None_state_array, nd_entry_point_state)
    else:
        proposal_nd_entry_point_state_array = np.append(proposal_nd_entry_point_state_array, nd_entry_point_state)


    ## Store the nd exit_point states
    nd_exit_point_state = secondaries.exit_point(nd)
    ## Particles that do not exit nd is going to be 'None' object. We need to exclude them from the list.
    if(nd_exit_point_state == None):
        proposal_nd_exit_point_None_state_array = np.append(proposal_nd_exit_point_None_state_array, nd_exit_point_state)
    else:
        proposal_nd_exit_point_state_array = np.append(proposal_nd_exit_point_state_array, nd_exit_point_state)



## Printing out some important values.
print("Numer of Particles ", proposal_STATISTICS)
print()

print("glacial: entry ", len(proposal_glacial_entry_point_state_array))
print("glacial: did not enter ", len(proposal_glacial_entry_point_None_state_array))
print("glacial: exit ", len(proposal_glacial_exit_point_state_array))
print("glacial: did not exit ", len(proposal_glacial_exit_point_None_state_array))
print()

print("dolomite: entry ", len(proposal_dolomite_entry_point_state_array))
print("dolomite: did not enter ", len(proposal_dolomite_entry_point_None_state_array))
print("dolomite: exit ", len(proposal_dolomite_exit_point_state_array))
print("dolomite: did not exit ", len(proposal_dolomite_exit_point_None_state_array))
print()

print("ndc: entry ", len(proposal_ndc_entry_point_state_array))
print("ndc: did not enter ", len(proposal_ndc_entry_point_None_state_array))
print("ndc: exit ", len(proposal_ndc_exit_point_state_array))
print("ndc: did not exit ", len(proposal_ndc_exit_point_None_state_array))
print()

print("nd: entry ", len(proposal_nd_entry_point_state_array))
print("nd: did not enter ", len(proposal_nd_entry_point_None_state_array))
print("nd: exit ", len(proposal_nd_exit_point_state_array))
print("nd: did not exit ", len(proposal_nd_exit_point_None_state_array))
print()

print("final ", len(proposal_final_point_state_array))
print("final_None ", len(proposal_final_point_None_state_array))
print()
"""

"""
## Storing the glacial entry distance, energy, angles to proper array and file.
for i in proposal_glacial_entry_point_state_array:
    ## Propagated Distance
    proposal_glacial_ep_prop_dist = i.propagated_distance
    proposal_glacial_entry_point_prop_dist = np.append(proposal_glacial_entry_point_prop_dist, proposal_glacial_ep_prop_dist)


    ## Energy Difference
    proposal_glacial_ep_energy_diff = abs(i.energy - init_state.energy)/1000
    # Dividing by 1000 to convert MeV to GeV
    proposal_glacial_entry_point_energy_diff = np.append(proposal_glacial_entry_point_energy_diff, proposal_glacial_ep_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except. If the 'initial state position' is at the entry boundary of the geometry, then propagated distance will be 0.
    try:
        proposal_glacial_ep_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_glacial_ep_position_angle = 0
    #print("proposal_glacial_ep_position_angle ", proposal_glacial_ep_position_angle)

    proposal_glacial_entry_point_position_angle = np.append(proposal_glacial_entry_point_position_angle, proposal_glacial_ep_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the entry point direction with the initial point direction vector. And remember, direction vector is the normalized momentum vector. In proposal, we are using 'direction' vector, which is already normalized.
    proposal_glacial_ep_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_glacial_entry_point_momentum_angle = np.append(proposal_glacial_entry_point_momentum_angle, proposal_glacial_ep_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_glacial_ep_time_elapsed = i.time
    proposal_glacial_entry_point_time_elapsed = np.append(proposal_glacial_entry_point_time_elapsed, proposal_glacial_ep_time_elapsed)


## Storing the glacial exit distance, energy, angles to proper array.
for i in proposal_glacial_exit_point_state_array:
    ## Propagated Distance
    proposal_glacial_exp_prop_dist = i.propagated_distance
    proposal_glacial_exit_point_prop_dist = np.append(proposal_glacial_exit_point_prop_dist, proposal_glacial_exp_prop_dist)


    ## Energy Difference
    proposal_glacial_exp_energy_diff = abs(i.energy - init_state.energy)/1000
    # To convert MeV to GeV
    proposal_glacial_exit_point_energy_diff = np.append(proposal_glacial_exit_point_energy_diff, proposal_glacial_exp_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_glacial_exp_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_glacial_exp_position_angle = 0

    proposal_glacial_exit_point_position_angle = np.append(proposal_glacial_exit_point_position_angle, proposal_glacial_exp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector. And remember, direction vector is normalized momentum vector.
    proposal_glacial_exp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_glacial_exit_point_momentum_angle = np.append(proposal_glacial_exit_point_momentum_angle, proposal_glacial_exp_momentum_angle)


    ## Time Elapsed to reach Exit Point
    proposal_glacial_exp_time_elapsed = i.time
    proposal_glacial_exit_point_time_elapsed = np.append(proposal_glacial_exit_point_time_elapsed, proposal_glacial_exp_time_elapsed)






## Storing the dolomite entry distance, energy, angles to proper array and file.
for i in proposal_dolomite_entry_point_state_array:
    ## Propagated Distance
    proposal_dolomite_ep_prop_dist = i.propagated_distance
    proposal_dolomite_entry_point_prop_dist = np.append(proposal_dolomite_entry_point_prop_dist, proposal_dolomite_ep_prop_dist)


    ## Energy Difference
    proposal_dolomite_ep_energy_diff = abs(i.energy - init_state.energy)/1000
    # Dividing by 1000 to convert MeV to GeV
    proposal_dolomite_entry_point_energy_diff = np.append(proposal_dolomite_entry_point_energy_diff, proposal_dolomite_ep_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except. If the 'initial state position' is at the entry boundary of the geometry, then propagated distance will be 0.
    try:
        proposal_dolomite_ep_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_dolomite_ep_position_angle = 0
    #print("proposal_dolomite_ep_position_angle ", proposal_dolomite_ep_position_angle)

    proposal_dolomite_entry_point_position_angle = np.append(proposal_dolomite_entry_point_position_angle, proposal_dolomite_ep_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the entry point direction with the initial point direction vector. And remember, direction vector is the normalized momentum vector. In proposal, we are using 'direction' vector, which is already normalized.
    proposal_dolomite_ep_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_dolomite_entry_point_momentum_angle = np.append(proposal_dolomite_entry_point_momentum_angle, proposal_dolomite_ep_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_dolomite_ep_time_elapsed = i.time
    proposal_dolomite_entry_point_time_elapsed = np.append(proposal_dolomite_entry_point_time_elapsed, proposal_dolomite_ep_time_elapsed)


## Storing the dolomite exit distance, energy, angles to proper array.
for i in proposal_dolomite_exit_point_state_array:
    ## Propagated Distance
    proposal_dolomite_exp_prop_dist = i.propagated_distance
    proposal_dolomite_exit_point_prop_dist = np.append(proposal_dolomite_exit_point_prop_dist, proposal_dolomite_exp_prop_dist)


    ## Energy Difference
    proposal_dolomite_exp_energy_diff = abs(i.energy - init_state.energy)/1000
    # To convert MeV to GeV
    proposal_dolomite_exit_point_energy_diff = np.append(proposal_dolomite_exit_point_energy_diff, proposal_dolomite_exp_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_dolomite_exp_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_dolomite_exp_position_angle = 0

    proposal_dolomite_exit_point_position_angle = np.append(proposal_dolomite_exit_point_position_angle, proposal_dolomite_exp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector. And remember, direction vector is normalized momentum vector.
    proposal_dolomite_exp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_dolomite_exit_point_momentum_angle = np.append(proposal_dolomite_exit_point_momentum_angle, proposal_dolomite_exp_momentum_angle)


    ## Time Elapsed to reach Exit Point
    proposal_dolomite_exp_time_elapsed = i.time
    proposal_dolomite_exit_point_time_elapsed = np.append(proposal_dolomite_exit_point_time_elapsed, proposal_dolomite_exp_time_elapsed)






## Storing the ndc entry distance, energy, angles to proper array and file.
for i in proposal_ndc_entry_point_state_array:
    ## Propagated Distance
    proposal_ndc_ep_prop_dist = i.propagated_distance
    proposal_ndc_entry_point_prop_dist = np.append(proposal_ndc_entry_point_prop_dist, proposal_ndc_ep_prop_dist)


    ## Energy Difference
    proposal_ndc_ep_energy_diff = abs(i.energy - init_state.energy)/1000
    # Dividing by 1000 to convert MeV to GeV
    proposal_ndc_entry_point_energy_diff = np.append(proposal_ndc_entry_point_energy_diff, proposal_ndc_ep_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except. If the 'initial state position' is at the entry boundary of the geometry, then propagated distance will be 0.
    try:
        proposal_ndc_ep_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_ndc_ep_position_angle = 0
    #print("proposal_ndc_ep_position_angle ", proposal_ndc_ep_position_angle)

    proposal_ndc_entry_point_position_angle = np.append(proposal_ndc_entry_point_position_angle, proposal_ndc_ep_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the entry point direction with the initial point direction vector. And remember, direction vector is the normalized momentum vector. In proposal, we are using 'direction' vector, which is already normalized.
    proposal_ndc_ep_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_ndc_entry_point_momentum_angle = np.append(proposal_ndc_entry_point_momentum_angle, proposal_ndc_ep_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_ndc_ep_time_elapsed = i.time
    proposal_ndc_entry_point_time_elapsed = np.append(proposal_ndc_entry_point_time_elapsed, proposal_ndc_ep_time_elapsed)


## Storing the ndc exit distance, energy, angles to proper array.
for i in proposal_ndc_exit_point_state_array:
    ## Propagated Distance
    proposal_ndc_exp_prop_dist = i.propagated_distance
    proposal_ndc_exit_point_prop_dist = np.append(proposal_ndc_exit_point_prop_dist, proposal_ndc_exp_prop_dist)


    ## Energy Difference
    proposal_ndc_exp_energy_diff = abs(i.energy - init_state.energy)/1000
    # To convert MeV to GeV
    proposal_ndc_exit_point_energy_diff = np.append(proposal_ndc_exit_point_energy_diff, proposal_ndc_exp_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_ndc_exp_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_ndc_exp_position_angle = 0

    proposal_ndc_exit_point_position_angle = np.append(proposal_ndc_exit_point_position_angle, proposal_ndc_exp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector. And remember, direction vector is normalized momentum vector.
    proposal_ndc_exp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_ndc_exit_point_momentum_angle = np.append(proposal_ndc_exit_point_momentum_angle, proposal_ndc_exp_momentum_angle)


    ## Time Elapsed to reach Exit Point
    proposal_ndc_exp_time_elapsed = i.time
    proposal_ndc_exit_point_time_elapsed = np.append(proposal_ndc_exit_point_time_elapsed, proposal_ndc_exp_time_elapsed)






## Storing the nd entry distance, energy, angles to proper array and file.
for i in proposal_nd_entry_point_state_array:
    ## Propagated Distance
    proposal_nd_ep_prop_dist = i.propagated_distance
    proposal_nd_entry_point_prop_dist = np.append(proposal_nd_entry_point_prop_dist, proposal_nd_ep_prop_dist)


    ## Energy Difference
    proposal_nd_ep_energy_diff = abs(i.energy - init_state.energy)/1000
    # Dividing by 1000 to convert MeV to GeV
    proposal_nd_entry_point_energy_diff = np.append(proposal_nd_entry_point_energy_diff, proposal_nd_ep_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except. If the 'initial state position' is at the entry boundary of the geometry, then propagated distance will be 0.
    try:
        proposal_nd_ep_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_nd_ep_position_angle = 0
    #print("proposal_nd_ep_position_angle ", proposal_nd_ep_position_angle)

    proposal_nd_entry_point_position_angle = np.append(proposal_nd_entry_point_position_angle, proposal_nd_ep_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the entry point direction with the initial point direction vector. And remember, direction vector is the normalized momentum vector. In proposal, we are using 'direction' vector, which is already normalized.
    proposal_nd_ep_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_nd_entry_point_momentum_angle = np.append(proposal_nd_entry_point_momentum_angle, proposal_nd_ep_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_nd_ep_time_elapsed = i.time
    proposal_nd_entry_point_time_elapsed = np.append(proposal_nd_entry_point_time_elapsed, proposal_nd_ep_time_elapsed)


## Storing the nd exit distance, energy, angles to proper array.
for i in proposal_nd_exit_point_state_array:
    ## Propagated Distance
    proposal_nd_exp_prop_dist = i.propagated_distance
    proposal_nd_exit_point_prop_dist = np.append(proposal_nd_exit_point_prop_dist, proposal_nd_exp_prop_dist)


    ## Energy Difference
    proposal_nd_exp_energy_diff = abs(i.energy - init_state.energy)/1000
    # To convert MeV to GeV
    proposal_nd_exit_point_energy_diff = np.append(proposal_nd_exit_point_energy_diff, proposal_nd_exp_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_nd_exp_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_nd_exp_position_angle = 0

    proposal_nd_exit_point_position_angle = np.append(proposal_nd_exit_point_position_angle, proposal_nd_exp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector. And remember, direction vector is normalized momentum vector.
    proposal_nd_exp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_nd_exit_point_momentum_angle = np.append(proposal_nd_exit_point_momentum_angle, proposal_nd_exp_momentum_angle)


    ## Time Elapsed to reach Exit Point
    proposal_nd_exp_time_elapsed = i.time
    proposal_nd_exit_point_time_elapsed = np.append(proposal_nd_exit_point_time_elapsed, proposal_nd_exp_time_elapsed)






## Storing the final point distance, energy, angles to proper array.
for i in proposal_final_point_state_array:
    ## Propagated Distance
    proposal_fp_prop_dist = i.propagated_distance
    proposal_final_point_prop_dist = np.append(proposal_final_point_prop_dist, proposal_fp_prop_dist)


    ## Energy Difference
    proposal_fp_energy_diff = abs(i.energy - init_state.energy)/1000 # To convert MeV to GeV
    proposal_final_point_energy_diff = np.append(proposal_final_point_energy_diff, proposal_fp_energy_diff)


    ## Position Space Angle: we need to take the arc cos (base / hypotaneous) where base = propagation along y direction, hypotaneous = actual distance propagated. To avoid "Divide by zero" error, using try-except.
    try:
        proposal_fp_position_angle = math.acos((abs(i.position[1] - init_state.position[1])) / i.propagated_distance) * rad_to_deg
    except:
        proposal_fp_position_angle = 0

    proposal_final_point_position_angle = np.append(proposal_final_point_position_angle, proposal_fp_position_angle)


    ## Momentum Space Angle: we compute the arc cos of the dot product between the exit point direction with the initial point direction vector.  And remember, direction vector is normalized momentum vector.
    proposal_fp_momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
    proposal_final_point_momentum_angle = np.append(proposal_final_point_momentum_angle, proposal_fp_momentum_angle)


    ## Time Elapsed to reach Entry Point
    proposal_fp_time_elapsed = i.time
    proposal_final_point_time_elapsed = np.append(proposal_final_point_time_elapsed, proposal_fp_time_elapsed)








## In order to store the values in a file, we will create a text file. That file will be created using Pandas DataFrame feature. First we need to create a dictionary to hold the arrays.

data_dict = {
# glacial
  "glacial_ep_prop_dist": proposal_glacial_entry_point_prop_dist,
  "glacial_ep_energy_diff": proposal_glacial_entry_point_energy_diff,
  "glacial_ep_position_angle": proposal_glacial_entry_point_position_angle,
  "glacial_ep_momentum_angle": proposal_glacial_entry_point_momentum_angle,
  "glacial_ep_time_elapsed": proposal_glacial_entry_point_time_elapsed,

  "glacial_exp_prop_dist": proposal_glacial_exit_point_prop_dist,
  "glacial_exp_energy_diff": proposal_glacial_exit_point_energy_diff,
  "glacial_exp_position_angle": proposal_glacial_exit_point_position_angle,
  "glacial_exp_momentum_angle": proposal_glacial_exit_point_momentum_angle,
  "glacial_exp_time_elapsed": proposal_glacial_exit_point_time_elapsed,

# dolomite
  "dolomite_ep_prop_dist": proposal_dolomite_entry_point_prop_dist,
  "dolomite_ep_energy_diff": proposal_dolomite_entry_point_energy_diff,
  "dolomite_ep_position_angle": proposal_dolomite_entry_point_position_angle,
  "dolomite_ep_momentum_angle": proposal_dolomite_entry_point_momentum_angle,
  "dolomite_ep_time_elapsed": proposal_dolomite_entry_point_time_elapsed,

  "dolomite_exp_prop_dist": proposal_dolomite_exit_point_prop_dist,
  "dolomite_exp_energy_diff": proposal_dolomite_exit_point_energy_diff,
  "dolomite_exp_position_angle": proposal_dolomite_exit_point_position_angle,
  "dolomite_exp_momentum_angle": proposal_dolomite_exit_point_momentum_angle,
  "dolomite_exp_time_elapsed": proposal_dolomite_exit_point_time_elapsed,

# ndc
  "ndc_ep_prop_dist": proposal_ndc_entry_point_prop_dist,
  "ndc_ep_energy_diff": proposal_ndc_entry_point_energy_diff,
  "ndc_ep_position_angle": proposal_ndc_entry_point_position_angle,
  "ndc_ep_momentum_angle": proposal_ndc_entry_point_momentum_angle,
  "ndc_ep_time_elapsed": proposal_ndc_entry_point_time_elapsed,

  "ndc_exp_prop_dist": proposal_ndc_exit_point_prop_dist,
  "ndc_exp_energy_diff": proposal_ndc_exit_point_energy_diff,
  "ndc_exp_position_angle": proposal_ndc_exit_point_position_angle,
  "ndc_exp_momentum_angle": proposal_ndc_exit_point_momentum_angle,
  "ndc_exp_time_elapsed": proposal_ndc_exit_point_time_elapsed,

# nd
  "nd_ep_prop_dist": proposal_nd_entry_point_prop_dist,
  "nd_ep_energy_diff": proposal_nd_entry_point_energy_diff,
  "nd_ep_position_angle": proposal_nd_entry_point_position_angle,
  "nd_ep_momentum_angle": proposal_nd_entry_point_momentum_angle,
  "nd_ep_time_elapsed": proposal_nd_entry_point_time_elapsed,

  "nd_exp_prop_dist": proposal_nd_exit_point_prop_dist,
  "nd_exp_energy_diff": proposal_nd_exit_point_energy_diff,
  "nd_exp_position_angle": proposal_nd_exit_point_position_angle,
  "nd_exp_momentum_angle": proposal_nd_exit_point_momentum_angle,
  "nd_exp_time_elapsed": proposal_nd_exit_point_time_elapsed,

# final point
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

# set max columns to none
pd.set_option("display.max_columns", None)

# set max rows to none
pd.set_option("display.max_rows", None)

# set width to 1000
pd.set_option('display.width', 10000)

#print(df)


## Creating a text file to write df
fhand = open("3GeV_inputfile_proposal_along_y_data.txt", "w")
fhand.write(str(df))
fhand.close()
"""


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
