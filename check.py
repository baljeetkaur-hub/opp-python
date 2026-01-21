import os
print("Current Directory:", os.getcwd())
print("Files in this directory:", os.listdir())
print("Is 'library' folder here?", os.path.exists('library'))