import os
import random
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

class FileSorterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Sorter")
        self.root.geometry("400x200")

        self.label = tk.Label(root, text="Select a directory to manage:")
        self.label.pack(pady=10)

        self.select_button = tk.Button(root, text="Browse Folder", command=self.select_directory)
        self.select_button.pack(pady=5)

        self.sort_button = tk.Button(root, text="Sort Files", command=self.sort_files, state=tk.DISABLED)
        self.sort_button.pack(pady=20)

        self.source_dir = ""

    def select_directory(self):
        self.source_dir = filedialog.askdirectory()
        if self.source_dir:
            self.label.config(text=f"Selected Directory:\n{self.source_dir}")
            self.sort_button.config(state=tk.NORMAL)

    def rename_file(self, entry_path):
        directory, original_name = os.path.split(entry_path)
        name, ext = os.path.splitext(original_name)
        random_number = str(random.randint(1, 100))
        new_name = f'{name}_{random_number}{ext}'
        return os.path.join(directory, new_name)

    def move_file(self, dest, entry):
        original_path = entry.path
        name = entry.name
        dest_path = os.path.join(dest, name)

        if not os.path.exists(dest):
            os.makedirs(dest)

        if os.path.exists(dest_path):
            new_path = self.rename_file(original_path)
            os.rename(original_path, new_path)
            shutil.move(new_path, dest)
        else:
            shutil.move(original_path, dest)

    def sort_files(self):
        if not self.source_dir:
            messagebox.showwarning("No Directory Selected", "Please select a directory first.")
            return

        dest_videos = os.path.join(self.source_dir, "videos")
        dest_music = os.path.join(self.source_dir, "music")
        dest_images = os.path.join(self.source_dir, "images")
        dest_docs = os.path.join(self.source_dir, "docs")
        dest_other = os.path.join(self.source_dir, "Others")

        entries = os.scandir(self.source_dir)
        for entry in entries:
            if entry.is_file():
                name = entry.name.lower()
                if name.endswith(('.pdf', '.xlsx', '.docx')):
                    dest = dest_docs
                elif name.endswith(('.mp4', '.mkv', '.avi')):
                    dest = dest_videos
                elif name.endswith(('.mp3', '.wav', '.aac')):
                    dest = dest_music
                elif name.endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                    dest = dest_images
                else:
                    dest = dest_other
                self.move_file(dest, entry)

        messagebox.showinfo("Success", "Files Sorted Successfully!")

if __name__ == '__main__':
    root = tk.Tk()
    app = FileSorterApp(root)
    root.mainloop()
