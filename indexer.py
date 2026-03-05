import os

def build_folder_map(root_path):
    """
    Scans the given path and creates a dictionary mapping folder names to their full paths.
    """
    folder_map = {}
    print(f"Scanning: {root_path} ... Please wait.")
    
    # os.walk goes through every folder and subfolder automatically
    for dirpath, dirnames, filenames in os.walk(root_path):
        # Get just the name of the current folder, not the whole path
        folder_name = os.path.basename(dirpath)
        
        # Add it to our map if we haven't seen this folder name yet
        # We convert the name to lowercase so "Games" and "games" are treated the same
        if folder_name.lower() not in folder_map and folder_name != "":
            folder_map[folder_name.lower()] = dirpath
            
    return folder_map

# This block tests the code when we run this file directly
if __name__ == "__main__":
    print("--- Drive Indexer Test ---")
    # We will test it on your current project folder first, not the whole D: drive yet.
    current_directory = os.getcwd() 
    
    my_map = build_folder_map(current_directory)
    
    print(f"\nSuccess! Found {len(my_map)} folders.")
    print("Here is a sample of what the app memorized:")
    
    # Print out up to 5 folders to prove it works
    count = 0
    for name, path in my_map.items():
        print(f"Folder '{name}' is located at: {path}")
        count += 1
        if count >= 5:
            break