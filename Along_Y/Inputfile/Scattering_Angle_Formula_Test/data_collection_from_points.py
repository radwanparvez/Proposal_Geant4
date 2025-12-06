import numpy as np
import math


#def data_collection_from_points(point_name):
def data_collection(state_array, prop_dist_array, energy_diff_array, position_angle_array, momentum_angle_array, time_elapsed_array, init_state, rad_to_deg):

    for i in state_array:
        # Propagated Distance
        prop_dist = i.propagated_distance
        prop_dist_array = np.append(prop_dist_array, prop_dist)

        # Energy Difference
        energy_diff = abs(i.energy - init_state.energy) / 1000
        energy_diff_array = np.append(energy_diff_array, energy_diff)

        # Position Space Angle
        try:
            position_angle = math.acos((i.position[2] - init_state.position[2]) / i.propagated_distance) * rad_to_deg
        except:
            position_angle = 0
        position_angle_array = np.append(position_angle_array, position_angle)

        # Momentum Space Angle
        momentum_angle = math.acos((i.direction[0] * init_state.direction[0]) + (i.direction[1] * init_state.direction[1]) + (i.direction[2] * init_state.direction[2])) * rad_to_deg
        momentum_angle_array = np.append(momentum_angle_array, momentum_angle)

        # Time Elapsed to reach Entry Point
        time_elapsed = i.time
        time_elapsed_array = np.append(time_elapsed_array, time_elapsed)

    return prop_dist_array, energy_diff_array, position_angle_array, momentum_angle_array, time_elapsed_array
