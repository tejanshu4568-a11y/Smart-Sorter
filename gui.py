import customtkinter as ctk
from tkinter import filedialog
import os

def ask_user_for_folder(category_name):
    """Pops up a modern GUI asking the user where to create the new category folder."""
    # Setup the visual theme
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    app = ctk.CTk()
    app.title("Smart Sorter - Action Required")
    app.geometry("500x250")
    
    selected_path = ctk.StringVar()
    
    def choose_dir():
        # Opens the standard Windows file explorer dialog
        dir_path = filedialog.askdirectory(title=f"Where should we put '{category_name}'?")
        if dir_path:
            # Construct the final path for the new folder
            new_folder_path = os.path.join(dir_path, category_name)
            selected_path.set(new_folder_path)
            app.quit()

    def cancel():
        selected_path.set("")
        app.quit()

    # Build the text and buttons on the screen
    label = ctk.CTkLabel(app, text=f"Folder for '{category_name}' does not exist.", font=("Arial", 18, "bold"))
    label.pack(pady=30)
    
    sub_label = ctk.CTkLabel(app, text="Please select a master location to create this new folder.")
    sub_label.pack(pady=5)
    
    btn_choose = ctk.CTkButton(app, text="Select Location", font=("Arial", 14), command=choose_dir)
    btn_choose.pack(pady=10)
    
    btn_cancel = ctk.CTkButton(app, text="Skip File", fg_color="#8B0000", hover_color="#600000", command=cancel)
    btn_cancel.pack(pady=5)
    
    app.mainloop()
    app.destroy()
    
    return selected_path.get()

# Test the popup
if __name__ == "__main__":
    print("Testing the GUI popup...")
    chosen_path = ask_user_for_folder("Data Engineering")
    print(f"You selected to create the folder at: {chosen_path}")