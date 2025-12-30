from scyjava import jimport
import imagej
import os


ij = imagej.init(mode="interactive")

# Correct Java imports
IJ = jimport('ij.IJ')
FileSaver = jimport('ij.io.FileSaver')
OpenDialog = jimport('ij.io.OpenDialog')

IJ.run("Clear Results");  #clear results

od = OpenDialog("Choose a file", None)
filename = od.getFileName()
directory =  od.getDirectory()
path = od.getPath()

imp = IJ.openImage(path)
# imp.show() #show the image

IJ.run(imp, "8-bit", "");
IJ.run(imp, "Make Binary", "");
IJ.run(imp, "Watershed", ""); #
IJ.run("Set Measurements...", "area min redirect=None decimal=3"); #set measurements
IJ.run(imp, "Analyze Particles...", "display");
IJ.run(imp, "Close All", "");

#save the results table as a CSV
save_string = directory + 'Results_simulatedcell.csv' #generate a string to save file to image directory
IJ.saveAs("Results", save_string);