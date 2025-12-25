###Jython Script to find size of cirlces made
from scyjava import jimport
import imagej

ij = imagej.init(mode="interactive")

# Correct Java imports
IJ = jimport('ij.IJ')
FileSaver = jimport('ij.io.FileSaver')
OpenDialog = jimport('ij.io.OpenDialog')


# use this when in imagej editor
# from ij import IJ
# from ij.io import FileSaver
# from ij.io import OpenDialog

import os

IJ.run('Clear Results') #clear resutls table

od = OpenDialog("Chose a file", None) #open a chose file dialog box, go through and select the file that you want to analyze/measure
filename = od.getFileName() #file name
directory = od.getDirectory() #directory path
path = od.getPath() #full path

# #open image
imp = IJ.openImage(path)

# imp.show() #show image

# #convert to 8 bit
IJ.run(imp, "8-bit", "");

#set measuremtns we want
IJ.run(imp, 'Properties...', 'channels=1 slices=1 frames=1 unit=inch pixel_width=1 pixel_height=1 voxel_depth=1.0000000'); #`set image properties`
IJ.run("Set Measurements...", "area mean redirect=None decimal=3");  #set measurements to area and mean
IJ.run(imp, 'Analyze Particles...', 'display'); #analyze particles

#save string
save_string = directory + 'results_random_circles.csv'
#save results table
IJ.saveAs('Results', save_string)

#sdflksdflkjsldfjs
print('Results saved to: ' + save_string)