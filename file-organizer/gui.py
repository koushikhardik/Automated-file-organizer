import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from file_organizer import FileOrganizer
from duplicate_finder import DuplicateFinder
from report_generator import ReportGenerator

class SimpleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer Pro")
        self.root.geometry("600x500")
        
        self.folder = None
        
        # Title
        tk.Label(root, text="📁 File Organizer Pro", 
                font=("Arial", 18, "bold")).pack(pady=20)
        
        # Browse button
        tk.Button(root, text="Select Folder", 
                 command=self.select_folder,
                 bg="blue", fg="white", 
                 font=("Arial", 12)).pack(pady=10)
        
        # Folder label
        self.folder_label = tk.Label(root, text="No folder selected")
        self.folder_label.pack()
        
        # Action buttons frame
        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Organize Files",
                 command=self.organize, width=15).grid(row=0, column=0, padx=5)
        
        tk.Button(button_frame, text="Find Duplicates",
                 command=self.find_duplicates, width=15).grid(row=0, column=1, padx=5)
        
        tk.Button(button_frame, text="Delete Duplicates",
                 command=self.delete_duplicates, width=15).grid(row=1, column=0, padx=5, pady=5)
        
        tk.Button(button_frame, text="Generate Report",
                 command=self.generate_report, width=15).grid(row=1, column=1, padx=5, pady=5)
        
        # Output console
        tk.Label(root, text="Output:").pack()
        self.console = scrolledtext.ScrolledText(root, height=15, width=70)
        self.console.pack(pady=10)
        
        self.duplicates_info = None
    
    def log(self, message):
        """Print message to console"""
        self.console.insert(tk.END, message + "\n")
        self.console.see(tk.END)
    
    def select_folder(self):
        """Select folder"""
        self.folder = filedialog.askdirectory()
        if self.folder:
            self.folder_label.config(text=f"Selected: {self.folder}")
            self.log(f"✅ Selected: {self.folder}")
    
    def organize(self):
        """Organize files"""
        if not self.folder:
            messagebox.showwarning("Error", "Select a folder first!")
            return
        
        self.log("\n🗂️  Organizing files...")
        organizer = FileOrganizer(self.folder)
        stats = organizer.organize()
        self.log(f"✅ Organized {stats['organized_files']} files!")
        messagebox.showinfo("Success", f"Organized {stats['organized_files']} files!")
    
    def find_duplicates(self):
        """Find duplicates"""
        if not self.folder:
            messagebox.showwarning("Error", "Select a folder first!")
            return
        
        self.log("\n🔍 Finding duplicates...")
        finder = DuplicateFinder(self.folder)
        duplicates, stats = finder.find_duplicates()
        
        self.duplicates_info = (duplicates, finder)
        
        self.log(f"✅ Found {stats['duplicate_files']} duplicates")
        self.log(f"Space wasted: {finder.format_size(stats['space_wasted'])}")
        messagebox.showinfo("Results", 
            f"Found {stats['duplicate_files']} duplicates\n"
            f"Space: {finder.format_size(stats['space_wasted'])}")
    
    def delete_duplicates(self):
        """Delete duplicates"""
        if not self.duplicates_info:
            messagebox.showwarning("Error", "Find duplicates first!")
            return
        
        if messagebox.askyesno("Confirm", "Delete duplicates?"):
            duplicates, finder = self.duplicates_info
            deleted, freed = finder.delete_duplicates()
            self.log(f"✅ Deleted {deleted} files")
            self.log(f"Space freed: {finder.format_size(freed)}")
            messagebox.showinfo("Success", f"Deleted {deleted} files!")
    
    def generate_report(self):
        """Generate report"""
        if not self.folder:
            messagebox.showwarning("Error", "Select a folder first!")
            return
        
        self.log("\n📊 Generating report...")
        report_gen = ReportGenerator()
        
        # Dummy stats
        stats = {'total_files': 0, 'organized_files': 0, 
                'skipped_files': 0, 'files_by_category': {}}
        
        report_file = report_gen.generate_organization_report(stats, 'txt')
        self.log(f"✅ Report: {report_file}")
        messagebox.showinfo("Success", f"Report saved!")

if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleGUI(root)
    root.mainloop()