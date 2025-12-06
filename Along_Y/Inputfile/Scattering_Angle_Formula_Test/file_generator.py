import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

##File Format
# 0(event number) 1(number of particle)
# 1 13(particle id) 0 0 0 0 0(Px) -50(Py) 0(Pz) 50(Energy) 0.10566(mass) 0(X-position) 10000(Y-Position) 500(Z-Position) -10000.0(time)

# Energy unit in GeV

fhand = open("radwan_input_file.txt", "w")
"""
## Generating 2GeV
for i in range(3000):
    fhand.write("0 1\n")
    fhand.write("1 13 0 0 0 0 0 -2 0 2 0.10566 0 10000 500 -10000.0\n")
fhand.close()
"""

"""
## Generating 3GeV
for i in range(10000):
    fhand.write("0 1\n")
    fhand.write("1 13 0 0 0 0 0 -3 0 3 0.10566 0 10000 500 -10000.0\n")
fhand.close()
"""


## Generating 7GeV
for i in range(10000):
    fhand.write("0 1\n")
    fhand.write("1 13 0 0 0 0 0 -7 0 7 0.10566 0 10000 500 -10000.0\n")
fhand.close()


"""
## Generating 10GeV
for i in range(10000):
    fhand.write("0 1\n")
    fhand.write("1 13 0 0 0 0 0 -10 0 10 0.10566 0 10000 500 -10000.0\n")
fhand.close()
"""

"""
## Generating 40GeV
for i in range(10000):
    fhand.write("0 1\n")
    fhand.write("1 13 0 0 0 0 0 -40 0 40 0.10566 0 10000 500 -10000.0\n")
fhand.close()
"""
