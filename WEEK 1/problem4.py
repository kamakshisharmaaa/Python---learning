import os

# Specify the directory. here / means current working directory where python 
# is working 

directory = "/"

# directory = "C:\\"
# this one is for when you want to know about any other directory where python
# is not working 



# Print the contents of the directory
for item in os.listdir(directory):
    print(item)