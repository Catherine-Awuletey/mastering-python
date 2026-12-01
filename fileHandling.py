import os

# # create a file
# with open("file.txt", "x") as f:
#     f.write("Hello, World!")
#     # f.close()
#     print(f.read())

# checks and removes a file
if os.path.exists("file.txt"):
    os.remove("file.txt")
else:
    print("The file does not exist.")    


    