import os
import shutil

# The master dictionary of extensions and their automatic folder names
EXTENSION_MAP = {
    # System & Executables
    '.exe': 'Applications', '.msi': 'Installers', '.dll': 'System Files', '.bat': 'Scripts',
    # Documents
    '.pdf': 'PDF Documents', '.docx': 'Word Documents', '.doc': 'Word Documents',
    '.pptx': 'Presentations', '.ppt': 'Presentations', '.xlsx': 'Spreadsheets',
    '.xls': 'Spreadsheets', '.csv': 'Spreadsheets', '.txt': 'Text Files',
    # Images
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images', '.svg': 'Images',
    # Audio/Video
    '.mp4': 'Videos', '.mkv': 'Videos', '.mp3': 'Audio', '.wav': 'Audio',
    # Archives
    '.zip': 'Archives', '.rar': 'Archives', '.7z': 'Archives'
}

def sort_inbox(inbox_path, target_drive_path):
    print("\n--- STARTING AUTOMATIC EXTENSION SORT ---")
    
    for filename in os.listdir(inbox_path):
        file_path = os.path.join(inbox_path, filename)
        
        # Skip if it is a folder
        if os.path.isdir(file_path):
            continue
            
        ext = os.path.splitext(filename)[1].lower()
        
        # Determine the category strictly based on the extension map
        if ext in EXTENSION_MAP:
            category = EXTENSION_MAP[ext]
        elif ext:
            # If unknown, generate a clean name (e.g., .xyz becomes 'XYZ Files')
            category = f"{ext[1:].upper()} Files"
        else:
            category = "Unknown Files"
            
        print(f"Moving: [{filename}] -> {category}")
        
        # AUTO-CREATE THE FOLDER: No more GUI popups. 
        # It creates the folder directly in your target path if it doesn't exist.
        destination_folder = os.path.join(target_drive_path, category)
        os.makedirs(destination_folder, exist_ok=True)
        
        # Move the file safely
        shutil.move(file_path, os.path.join(destination_folder, filename))
        
    print("\n--- ALL FILES SORTED ---")

# For testing this file directly
if __name__ == "__main__":
    current_dir = os.getcwd()
    inbox_dir = os.path.join(current_dir, "TestInbox")
    
    if not os.path.exists(inbox_dir):
        print(f"ERROR: Could not find '{inbox_dir}'. Please create it.")
    else:
        sort_inbox(inbox_dir, current_dir)