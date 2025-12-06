# Implementation of matplotlib function
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np


## Number of files
nmbr_of_files = 8


## Geant 3Gev
fhand_geant_3GeV = open("3GeV_singlegen_geant_along_y_data.txt", "r")
#fhand_geant_3GeV = open("3GeV_inputfile_geant_along_y_data.txt", "r")
geant_3GeV_line_nmbr = len(fhand_geant_3GeV.readlines())
fhand_geant_3GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

## Creating 2D arrays filled with 0
prop_dist = np.zeros([geant_3GeV_line_nmbr,nmbr_of_files])

## Number of particles counter variable for geant
geant_3GeV_counter = 0
for line in fhand_geant_3GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[5])

    ## Updating values in the 0th column
    for i in range(geant_3GeV_line_nmbr):
        if i == geant_3GeV_counter:
            prop_dist[i][0] = geant_fp_prop_dist
        else:
            continue
    geant_3GeV_counter = geant_3GeV_counter + 1




## Proposal 3Gev
fhand_proposal_3GeV = open("3GeV_singlegen_proposal_along_y_data.txt", "r")
proposal_3GeV_line_nmbr = len(fhand_proposal_3GeV.readlines())
fhand_proposal_3GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_proposal):
#    pass


## Number of particles counter variable for proposal
proposal_3GeV_counter = 0
for line in fhand_proposal_3GeV:
    line = line.strip("\n")
    words = line.split()
    if len(words) < 16:
        continue
    else:
        words = list(map(float, words)) # Convert str to float
        words.pop(0) # Exclude 0th element in words, as that is just index

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 0th column
    for i in range(proposal_3GeV_line_nmbr):
        if i == proposal_3GeV_counter:
            prop_dist[i][1] = proposal_fp_prop_dist
        else:
            continue
    proposal_3GeV_counter = proposal_3GeV_counter + 1






## Geant 7Gev
fhand_geant_7GeV = open("7GeV_singlegen_geant_along_y_data.txt", "r")
geant_7GeV_line_nmbr = len(fhand_geant_7GeV.readlines())
fhand_geant_7GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

#prop_dist = np.zeros([geant_7GeV_line_nmbr,nmbr_of_files])
## Number of particles counter variable for geant
geant_7GeV_counter = 0
for line in fhand_geant_7GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[5])

    ## Updating values in the 0th column
    for i in range(geant_7GeV_line_nmbr):
        if i == geant_7GeV_counter:
            prop_dist[i][2] = geant_fp_prop_dist
        else:
            continue
    geant_7GeV_counter = geant_7GeV_counter + 1




## Proposal 7Gev
fhand_proposal_7GeV = open("7GeV_singlegen_proposal_along_y_data.txt", "r")
proposal_7GeV_line_nmbr = len(fhand_proposal_7GeV.readlines())
fhand_proposal_7GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_proposal):
#    pass


## Number of particles counter variable for proposal
proposal_7GeV_counter = 0
for line in fhand_proposal_7GeV:
    line = line.strip("\n")
    words = line.split()
    if len(words) < 16:
        continue
    else:
        words = list(map(float, words)) # Convert str to float
        words.pop(0) # Exclude 0th element in words, as that is just index

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 0th column
    for i in range(proposal_7GeV_line_nmbr):
        if i == proposal_7GeV_counter:
            prop_dist[i][3] = proposal_fp_prop_dist
        else:
            continue
    proposal_7GeV_counter = proposal_7GeV_counter + 1






## Geant 10 Gev
fhand_geant_10GeV = open("10GeV_singlegen_geant_along_y_data.txt", "r")
geant_10GeV_line_nmbr = len(fhand_geant_10GeV.readlines())
fhand_geant_10GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

#prop_dist = np.zeros([geant_10GeV_line_nmbr,nmbr_of_files])
## Number of particles counter variable for geant
geant_10GeV_counter = 0
for line in fhand_geant_10GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[5])

    ## Updating values in the 0th column
    for i in range(geant_10GeV_line_nmbr):
        if i == geant_10GeV_counter:
            prop_dist[i][4] = geant_fp_prop_dist
        else:
            continue
    geant_10GeV_counter = geant_10GeV_counter + 1




## Proposal 10Gev
fhand_proposal_10GeV = open("10GeV_singlegen_proposal_along_y_data.txt", "r")
proposal_10GeV_line_nmbr = len(fhand_proposal_10GeV.readlines())
fhand_proposal_10GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_proposal):
#    pass
## Number of particles counter variable for proposal
proposal_10GeV_counter = 0
for line in fhand_proposal_10GeV:
    line = line.strip("\n")
    words = line.split()
    if len(words) < 16:
        continue
    else:
        words = list(map(float, words)) # Convert str to float
        words.pop(0) # Exclude 0th element in words, as that is just index

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 0th column
    for i in range(proposal_10GeV_line_nmbr):
        if i == proposal_10GeV_counter:
            prop_dist[i][5] = proposal_fp_prop_dist
        else:
            continue
    proposal_10GeV_counter = proposal_10GeV_counter + 1






## Geant 50Gev
fhand_geant_50GeV = open("50GeV_singlegen_geant_along_y_data.txt", "r")
geant_50GeV_line_nmbr = len(fhand_geant_50GeV.readlines())
fhand_geant_50GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

## Number of particles counter variable for geant
geant_50GeV_counter = 0
for line in fhand_geant_50GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[5])

    ## Updating values in the 0th column
    for i in range(geant_50GeV_line_nmbr):
        if i == geant_50GeV_counter:
            prop_dist[i][6] = geant_fp_prop_dist
        else:
            continue
    geant_50GeV_counter = geant_50GeV_counter + 1




## Proposal 50Gev
fhand_proposal_50GeV = open("50GeV_singlegen_proposal_along_y_data.txt", "r")
proposal_50GeV_line_nmbr = len(fhand_proposal_50GeV.readlines())
fhand_proposal_50GeV.seek(0) # file handle cursor should be retained to 0th position
## Another way to count numbers for big files
#for count, line in enumerate(fhand_proposal):
#    pass


## Number of particles counter variable for proposal
proposal_50GeV_counter = 0
for line in fhand_proposal_50GeV:
    line = line.strip("\n")
    words = line.split()
    if len(words) < 16:
        continue
    else:
        words = list(map(float, words)) # Convert str to float
        words.pop(0) # Exclude 0th element in words, as that is just index

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 0th column
    for i in range(proposal_50GeV_line_nmbr):
        if i == proposal_50GeV_counter:
            prop_dist[i][7] = proposal_fp_prop_dist
        else:
            continue
    proposal_50GeV_counter = proposal_50GeV_counter + 1



#print(prop_dist)


"""
plt.hist(prop_dist[ :,0], 50, range = [400, 800], color = "red", edgecolor = "black", histtype = "bar", label = "geant_3GeV")
plt.hist(prop_dist[ :,1], 50, range = [400, 800], color = "green", histtype = "step", label = "proposal_3GeV")


plt.hist(prop_dist[ :,2], 50, range = [800, 1700], color = "orange",  edgecolor = "black", histtype = "bar", label = "geant_7GeV")
plt.hist(prop_dist[ :,3], 50, range = [800, 1700], color = "darkmagenta", histtype = "step", label = "proposal_7GeV")


plt.hist(prop_dist[ :,4], 50, range = [1250, 2300], color = "pink", edgecolor = "black", histtype = "bar", label = "geant_10GeV")
plt.hist(prop_dist[ :,5], 50, range = [1250, 2300], color = "navy", histtype = "step", label = "proposal_10GeV")


plt.hist(prop_dist[ :,6], 50, range = [2000, 12000], color = "cyan", edgecolor = "black", histtype = "bar", label = "geant_50GeV")
plt.hist(prop_dist[ :,7], 50, range = [2000, 12000], color = "black", histtype = "step", label = "proposal_50GeV")


plt.legend()
plt.title("Histo ")
plt.xlabel("final propagated distance (cm)")
plt.ylabel("frequency")


plt.tight_layout()
plt.show()
"""




## Plotting
# To plot, say, 7GeV particles, change from 3GeV:
# 1. geant_3GeV to geant_7GeV (similar for proposal);
# 2. prop_dist[:,0] to prop_dist[:,2] (similar for proposal);
# 3. range = [400, 800] to range = [800, 1700] (similar for proposal).
# 4. label = "geant_3GeV" to label = "geant_7GeV" (similar for proposal);
# 5. edgecolor = "red" to edgecolor = "orange" (similar for proposal);
# 6. in calculate error, ax1.errorbar(): color = "red" to color = "orange" (similar for proposal);
# 7. in percent difference, ax2.set_xlim(): range = [400, 800] to range = [800, 1700] (similar for proposal).

geant_3GeV = prop_dist[ :,0]
proposal_3GeV = prop_dist[ :,1]

fig, (ax1, ax2) = plt.subplots(nrows = 2, ncols = 1)

nbins = 50

bin_val_geant, bins_geant, patches_geant = ax1.hist(geant_3GeV, nbins, range = [400, 800], edgecolor = "red", histtype = "step", label = "geant_3GeV")
bin_val_proposal, bins_proposal, patches_proposal = ax1.hist(proposal_3GeV, nbins, range = [400, 800], edgecolor = "green", histtype = "step", label = "proposal_3GeV")

#bin_val_geant = n = number of counts in each bins
#bins_geant = bins = value of the left side edge of each bins
#patches_geant = patches = individual rectangles used to create the histogram


# calculate bin centers
bin_centers_geant = 0.5 * (bins_geant[:-1] + bins_geant[1:])
bin_centers_proposal = 0.5 * (bins_proposal[:-1] + bins_proposal[1:])

# calculate error
geant_error = np.array([])
proposal_error = np.array([])

for i in range(len(bin_val_geant)):
    if bin_val_geant[i] != 0:
        geant_error = np.append(geant_error, np.sqrt(bin_val_geant[i]))
    else:
        geant_error = np.append(geant_error, 0)

for i in range(len(bin_val_proposal)):
    if bin_val_proposal[i] != 0:
        proposal_error = np.append(proposal_error, np.sqrt(bin_val_proposal[i]))
    else:
        proposal_error = np.append(proposal_error, 0)



ax1.errorbar(bin_centers_geant, bin_val_geant, yerr=geant_error, fmt='o', color="red")
ax1.errorbar(bin_centers_proposal, bin_val_proposal, yerr=proposal_error, fmt='o', color="green")



ax1.legend()
ax1.set_title("Histo ")
ax1.set_xlabel("final propagated distance (cm)")
ax1.set_ylabel("frequency")



## Calculate Percent Difference
percent_diff = np.array([])
percent_diff_error = np.array([])

for i in range(len(bin_val_geant)):
    if bin_val_geant[i] != 0:
        prcnt_diff = 100*(bin_val_geant[i] - bin_val_proposal[i])/bin_val_geant[i]

        percent_diff = np.append(percent_diff, prcnt_diff)

        prcnt_diff_error = np.sqrt((2/bin_val_geant[i]) - (bin_val_proposal[i]/np.power(bin_val_geant[i], 2)) + (np.power(bin_val_proposal[i], 2)/np.power(bin_val_geant[i], 3))) * 100

        percent_diff_error = np.append(percent_diff_error, prcnt_diff_error)
    else:
        prcnt_diff = 0
        percent_diff = np.append(percent_diff, prcnt_diff)

        prcnt_diff_error = 0
        percent_diff_error = np.append(percent_diff_error, prcnt_diff_error)


ax2.scatter(bins_geant[:-1], percent_diff, label = "Percent Difference")
ax2.errorbar(bins_geant[:-1], percent_diff, yerr=percent_diff_error, fmt='o', color="black")
ax2.set_xlim(400, 800)



ax2.legend()
ax2.set_title("Percent Difference")
ax2.set_xlabel("final propagated distance (cm)")
ax2.set_ylabel("Percent Difference")


plt.tight_layout()
plt.show()
