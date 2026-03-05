import customtkinter as ctk
from tkinter import filedialog
from sorter import sort_inbox

# We use global variables to hold the paths the user selects
selected_source = ""
selected_target = ""

def run_menu():
    """Builds the main graphical menu for the application."""
    global selected_source, selected_target
    
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    app = ctk.CTk()
    app.title("Smart Sorter - Master Scanner")
    app.geometry("600x350")
    
    # Text variables that update the screen dynamically
    source_path_var = ctk.StringVar(value="No folder selected")
    target_path_var = ctk.StringVar(value="No folder selected")

    def choose_source():
        global selected_source
        dir_path = filedialog.askdirectory(title="Select the MESSY folder to organize")
        if dir_path:
            selected_source = dir_path
            source_path_var.set(selected_source)

    def choose_target():
        global selected_target
        dir_path = filedialog.askdirectory(title="Select your MASTER ORGANIZE drive/folder")
        if dir_path:
            selected_target = dir_path
            target_path_var.set(selected_target)

    def start_sorting():
        if not selected_source or not selected_target:
            print("ERROR: You must select both folders before starting.")
            return
        # Close the main menu window so the sorting engine can take over
        app.quit()

    # --- UI Layout ---
    title_label = ctk.CTkLabel(app, text="Batch File Organizer", font=("Arial", 24, "bold"))
    title_label.pack(pady=20)
    
    btn_source = ctk.CTkButton(app, text="1. Select Messy Folder (Inbox)", command=choose_source)
    btn_source.pack(pady=10)
    lbl_source = ctk.CTkLabel(app, textvariable=source_path_var, text_color="gray")
    lbl_source.pack(pady=5)
    
    btn_target = ctk.CTkButton(app, text="2. Select Master Drive/Folder", command=choose_target)
    btn_target.pack(pady=10)
    lbl_target = ctk.CTkLabel(app, textvariable=target_path_var, text_color="gray")
    lbl_target.pack(pady=5)
    
    btn_start = ctk.CTkButton(app, text="3. START ENGINE", font=("Arial", 16, "bold"), fg_color="green", hover_color="darkgreen", command=start_sorting)
    btn_start.pack(pady=20)
    
    app.mainloop()
    app.destroy()

# This is the actual execution order when you run the file
if __name__ == "__main__":
    # 1. Show the menu and wait for the user to pick folders and click Start
    run_menu()
    
    # 2. Once the menu closes, check if they actually selected paths
    if selected_source and selected_target:
        print(f"\n--- INITIATING BATCH SORT ---")
        print(f"Source Inbox: {selected_source}")
        print(f"Target Master Map: {selected_target}")
        
        # 3. Fire the engine we built in Phase 6
        sort_inbox(selected_source, selected_target)
        
        print("\n--- BATCH SORT COMPLETE ---")
    else:
        print("Application closed. No folders were selected.")