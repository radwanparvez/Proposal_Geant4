# Implementation of matplotlib function
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import numpy as np
from scipy.stats import ks_2samp
from scipy.stats import chisquare

## Plot Style
plt.rcParams['figure.figsize'] = (8, 6)
plt.rcParams['font.size'] = 14
plt.rcParams['lines.linewidth'] = 2
plt.rcParams['axes.labelsize'] = 16



## Number of files
nmbr_of_files = 10


## Geant 3Gev
fhand_geant_3GeV = open("3GeV_inputfile_geant_along_y_data.txt", "r")
geant_3GeV_line_nmbr = len(fhand_geant_3GeV.readlines())
## file handle cursor should be retained to 0th position
fhand_geant_3GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

## Creating 2D arrays filled with 0
# To create the 2D array, we need to have all the files with same number of lines. Otherwise there will be error. Since we made sure that all files have same line number and other file line number variable is not declared yet, therefore we are going to use the first files line number to set number of rows for the 2D array.
prop_dist = np.zeros([geant_3GeV_line_nmbr,nmbr_of_files])

## Number of particles counter variable for geant
geant_3GeV_counter = 0
for line in fhand_geant_3GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[10])

    ## Updating values in the 0th column
    for i in range(geant_3GeV_line_nmbr):
        if i == geant_3GeV_counter:
            prop_dist[i][0] = geant_fp_prop_dist
        else:
            continue
    geant_3GeV_counter = geant_3GeV_counter + 1




## Proposal 3Gev
fhand_proposal_3GeV = open("3GeV_inputfile_proposal_along_y_data.txt", "r")
proposal_3GeV_line_nmbr = len(fhand_proposal_3GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_proposal_3GeV.seek(0)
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
        # Convert str to float
        words = list(map(float, words))
        # Exclude 0th element in words, since that is just index
        words.pop(0)

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 1st column
    for i in range(proposal_3GeV_line_nmbr):
        if i == proposal_3GeV_counter:
            prop_dist[i][1] = proposal_fp_prop_dist
        else:
            continue
    proposal_3GeV_counter = proposal_3GeV_counter + 1






## Geant 7Gev
fhand_geant_7GeV = open("7GeV_inputfile_geant_along_y_data.txt", "r")
geant_7GeV_line_nmbr = len(fhand_geant_7GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_geant_7GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass


## Number of particles counter variable for geant
geant_7GeV_counter = 0
for line in fhand_geant_7GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[10])

    ## Updating values in the 2nd column
    for i in range(geant_7GeV_line_nmbr):
        if i == geant_7GeV_counter:
            prop_dist[i][2] = geant_fp_prop_dist
        else:
            continue
    geant_7GeV_counter = geant_7GeV_counter + 1




## Proposal 7Gev
fhand_proposal_7GeV = open("7GeV_inputfile_proposal_along_y_data.txt", "r")
proposal_7GeV_line_nmbr = len(fhand_proposal_7GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_proposal_7GeV.seek(0)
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
        # Convert str to float
        words = list(map(float, words))
        # Exclude 0th element in words, since that is just index
        words.pop(0)

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 3rd column
    for i in range(proposal_7GeV_line_nmbr):
        if i == proposal_7GeV_counter:
            prop_dist[i][3] = proposal_fp_prop_dist
        else:
            continue
    proposal_7GeV_counter = proposal_7GeV_counter + 1






## Geant 10 Gev
fhand_geant_10GeV = open("10GeV_inputfile_geant_along_y_data.txt", "r")
geant_10GeV_line_nmbr = len(fhand_geant_10GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_geant_10GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass


## Number of particles counter variable for geant
geant_10GeV_counter = 0
for line in fhand_geant_10GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[10])

    ## Updating values in the 4th column
    for i in range(geant_10GeV_line_nmbr):
        if i == geant_10GeV_counter:
            prop_dist[i][4] = geant_fp_prop_dist
        else:
            continue
    geant_10GeV_counter = geant_10GeV_counter + 1




## Proposal 10Gev
fhand_proposal_10GeV = open("10GeV_inputfile_proposal_along_y_data.txt", "r")
proposal_10GeV_line_nmbr = len(fhand_proposal_10GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_proposal_10GeV.seek(0)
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
        # Convert str to float
        words = list(map(float, words))
        # Exclude 0th element in words, since that is just index
        words.pop(0)

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 5th column
    for i in range(proposal_10GeV_line_nmbr):
        if i == proposal_10GeV_counter:
            prop_dist[i][5] = proposal_fp_prop_dist
        else:
            continue
    proposal_10GeV_counter = proposal_10GeV_counter + 1






## Geant 40Gev
fhand_geant_40GeV = open("40GeV_inputfile_geant_along_y_data.txt", "r")
geant_40GeV_line_nmbr = len(fhand_geant_40GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_geant_40GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

## Number of particles counter variable for geant
geant_40GeV_counter = 0
for line in fhand_geant_40GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[10])

    ## Updating values in the 6th column
    for i in range(geant_40GeV_line_nmbr):
        if i == geant_40GeV_counter:
            prop_dist[i][6] = geant_fp_prop_dist
        else:
            continue
    geant_40GeV_counter = geant_40GeV_counter + 1




## Proposal 40Gev
fhand_proposal_40GeV = open("40GeV_inputfile_proposal_along_y_data.txt", "r")
proposal_40GeV_line_nmbr = len(fhand_proposal_40GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_proposal_40GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_proposal):
#    pass


## Number of particles counter variable for proposal
proposal_40GeV_counter = 0
for line in fhand_proposal_40GeV:
    line = line.strip("\n")
    words = line.split()
    if len(words) < 16:
        continue
    else:
        # Convert str to float
        words = list(map(float, words))
        # Exclude 0th element in words, since that is just index
        words.pop(0)

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 7th column
    for i in range(proposal_40GeV_line_nmbr):
        if i == proposal_40GeV_counter:
            prop_dist[i][7] = proposal_fp_prop_dist
        else:
            continue
    proposal_40GeV_counter = proposal_40GeV_counter + 1










## Geant 50Gev
fhand_geant_50GeV = open("50GeV_inputfile_geant_along_y_data.txt", "r")
geant_50GeV_line_nmbr = len(fhand_geant_50GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_geant_50GeV.seek(0)
## Another way to count numbers for big files
#for count, line in enumerate(fhand_geant):
#    pass

## Number of particles counter variable for geant
geant_50GeV_counter = 0
for line in fhand_geant_50GeV:
    line = line.strip("\n")
    words = line.split()
    geant_fp_prop_dist = float(words[5])

    ## Updating values in the 8th column
    for i in range(geant_50GeV_line_nmbr):
        if i == geant_50GeV_counter:
            prop_dist[i][8] = geant_fp_prop_dist
        else:
            continue
    geant_50GeV_counter = geant_50GeV_counter + 1




## Proposal 50Gev
fhand_proposal_50GeV = open("50GeV_inputfile_proposal_along_y_data.txt", "r")
proposal_50GeV_line_nmbr = len(fhand_proposal_50GeV.readlines())
# file handle cursor should be retained to 0th position
fhand_proposal_50GeV.seek(0)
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
        # Convert str to float
        words = list(map(float, words))
        # Exclude 0th element in words, since that is just index
        words.pop(0)

    proposal_fp_prop_dist = words[10]

    ## Updating values in the 9th column
    for i in range(proposal_50GeV_line_nmbr):
        if i == proposal_50GeV_counter:
            prop_dist[i][9] = proposal_fp_prop_dist
        else:
            continue
    proposal_50GeV_counter = proposal_50GeV_counter + 1



#print(prop_dist)


"""
plt.hist(prop_dist[ :,0], 50, range = [550, 720], color = "red", edgecolor = "black", histtype = "bar", alpha = 0.3, label = "geant_3GeV")
plt.hist(prop_dist[ :,1], 50, range = [550, 720], color = "green", histtype = "step", label = "proposal_3GeV")


plt.hist(prop_dist[ :,2], 50, range = [1150, 1630], color = "orange",  edgecolor = "black", histtype = "bar", alpha = 0.6, label = "geant_7GeV")
plt.hist(prop_dist[ :,3], 50, range = [1150, 1630], color = "darkmagenta", histtype = "step", label = "proposal_7GeV")


plt.hist(prop_dist[ :,4], 50, range = [1600, 2300], color = "pink", edgecolor = "black", histtype = "bar", alpha = 0.6, label = "geant_10GeV")
plt.hist(prop_dist[ :,5], 50, range = [1600, 2300], color = "navy", histtype = "step", label = "proposal_10GeV")


plt.hist(prop_dist[ :,6], 50, range = [5000, 8650], color = "turquoise", edgecolor = "black", histtype = "bar", alpha = 1, label = "geant_40GeV")
plt.hist(prop_dist[ :,7], 50, range = [5000, 8650], color = "darkviolet", histtype = "step", label = "proposal_40GeV")



plt.hist(prop_dist[ :,8], 50, range = [6750, 11000], color = "dimgray", edgecolor = "black", histtype = "bar", alpha = 1, label = "geant_50GeV")
plt.hist(prop_dist[ :,9], 50, range = [6750, 11000], color = "deeppink", histtype = "step", label = "proposal_50GeV")


plt.legend()
#plt.title("Histogram: Final Point Propagated Distance - All Energies Together")
plt.title("Histogram: 50GeV Final Point Propagated Distance (Bar Plot)")
plt.xlabel("Final Point Propagated Distance (cm)")
plt.ylabel("Frequency")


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
# 8. Change the plot title.

"""
3GeV
geant_3GeV = prop_dist[ :,0]
proposal_3GeV = prop_dist[ :,1]
statistic, p_value = ks_2samp(geant_3GeV, proposal_3GeV)
range = [550, 720]
edgecolor = red, green
xy=(580, 100), xytext=(580, 100)


7GeV
geant_7GeV = prop_dist[ :,2]
proposal_7GeV = prop_dist[ :,3]
statistic, p_value = ks_2samp(geant_7GeV, proposal_7GeV)
range = [1200, 1700]
edgecolor = yellow, magenta
xy=(1300, 100), xytext=(1300, 100)


10GeV
geant_10GeV = prop_dist[ :,4]
proposal_10GeV = prop_dist[ :,5]
statistic, p_value = ks_2samp(geant_10GeV, proposal_10GeV)
range = [1600, 2300]
edgecolor = pink, blue
xy=(1700, 100), xytext=(1700, 100)


40GeV
geant_40GeV = prop_dist[ :,6]
proposal_40GeV = prop_dist[ :,7]
statistic, p_value = ks_2samp(geant_40GeV, proposal_40GeV)
range = [5000, 9000]
edgecolor = cyan, purple
xy=(6000, 100), xytext=(6000, 100)
"""


geant_3GeV = prop_dist[ :,0]
proposal_3GeV = prop_dist[ :,1]

"""
# Perform Kolmogorov-Smirnov test
statistic, p_value = ks_2samp(geant_3GeV, proposal_3GeV)

# Perform chi2 test test
#chi2_stat, p_value = chisquare(geant_3GeV, proposal_3GeV)

# Print the results
print("Kolmogorov-Smirnov Test:")
print("KS Statistic:", statistic)
print("P-value:", p_value)
"""
"""
print()
# Print the results
print("Chi-square Test:")
print("Statistic:", statistic)
print("P-value:", p_value)
"""
"""
# Interpret the results
alpha = 0.01  # significance level
if p_value < alpha:
    print("The distributions are different (reject null hypothesis).")
else:
    print("The distributions are the same (fail to reject null hypothesis).")


# Interpret the results
beta = 0.01  # significance level
if p_value < beta:
    print("The distributions are different (reject null hypothesis).")
else:
    print("The distributions are the same (fail to reject null hypothesis).")

"""

fig, (ax1, ax2) = plt.subplots(nrows = 2, ncols = 1)

nbins = 50

bin_val_geant, bins_geant, patches_geant = ax1.hist(geant_3GeV, nbins, range = [550, 720], edgecolor = "red", histtype = "step", label = "geant_3GeV")
bin_val_proposal, bins_proposal, patches_proposal = ax1.hist(proposal_3GeV, nbins, range = [550, 720], edgecolor = "green", histtype = "step", label = "proposal_3GeV")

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


#Plot mean
"""
ax1.axvline(np.mean(geant_3GeV), color = "red", linestyle = "--")
ax1.axvline(np.mean(proposal_3GeV), color = "green", linestyle = "--")
mean_difference = np.abs(np.mean(geant_3GeV)-np.mean(proposal_3GeV))

ax1.annotate(f'K-S Test\nstatistic = {statistic:.3f}\np_value = {p_value:.3f}\nsignificance level={alpha:.3f}\nmean difference ={mean_difference:.3f}', xy=(580, 100), xytext=(580, 100), bbox=dict(boxstyle='round,pad=0.5', fc='yellow', alpha=0.5))
"""

"""
ax1.annotate(f'Chi-square Test\nstatistic = {statistic:.3f}\np_value = {p_value:.3f}\nsignificance level={beta:.3f}\nmean difference ={mean_difference:.3f}', xy=(580, 100), xytext=(580, 100), bbox=dict(boxstyle='round,pad=0.5', fc='yellow', alpha=0.5))
"""

ax1.set_xlim(550, 720)
ax1.legend()
ax1.set_title("Histogram: 3GeV Final Point Propagated Distance", fontsize = 20)
ax1.set_xlabel("Propagated Distance (cm)")
ax1.set_ylabel("Frequency")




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
ax2.set_xlim(550, 720)
ax2.set_ylim(-50, 50)
ax2.axhline(0, color = "purple", linestyle = "--")


ax2.legend()
ax2.set_title("Percent Difference", fontsize = 20)
ax2.set_xlabel("Propagated Distance (cm)")
ax2.set_ylabel("Percent Difference")


plt.tight_layout()
plt.show()
