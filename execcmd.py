import os

def process_file():
    filename = input("Enter filename to process: ")
    os.system(f"cat ./data/{filename}")
    
process_file()