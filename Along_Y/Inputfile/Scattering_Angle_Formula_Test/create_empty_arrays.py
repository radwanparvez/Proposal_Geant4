import numpy as np

def create_arrays(point_names, array_type):
    array_dict = {}
    for a in point_names:
        for b in array_type:
            array_name = f"proposal_{a}_{b}"
            array_dict[array_name] = np.array([])
    return array_dict
