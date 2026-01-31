import os
import shutil
from pathlib import Path
from datetime import datetime

class FileOrganizer:
    """Organizes files into categorized folders"""
    
    # Define file type categories
    FILE_CATEGORIES = {
        'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.xls', '.pptx', '.ppt', '.csv'],
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
        'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma'],
        'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
        'Code': ['.py', '.java', '.cpp', '.c', '.js', '.html', '.css', '.php', '.sql'],
        'Executables': ['.exe', '.msi', '.apk', '.app', '.deb'],
        'Others': []  # Anything that doesn't fit above
    }
    
    def __init__(self, source_folder):
        """Initialize with source folder path"""
        self.source_folder = Path(source_folder)
        self.stats = {
            'total_files': 0,
            'organized_files': 0,
            'skipped_files': 0,
            'files_by_category': {},
            'errors': []
        }
    
    def get_file_category(self, file_extension):
        """Determine which category a file belongs to"""
        file_extension = file_extension.lower()
        
        for category, extensions in self.FILE_CATEGORIES.items():
            if file_extension in extensions:
                return category
        
        return 'Others'  # If no match found
    
    def create_category_folders(self):
        """Create folders for each category"""
        for category in self.FILE_CATEGORIES.keys():
            category_path = self.source_folder / category
            category_path.mkdir(exist_ok=True)
    
    def organize(self):
        """Main organization logic"""
        print(f"Starting organization of: {self.source_folder}")
        
        # Create category folders
        self.create_category_folders()
        
        # Get all files in the source folder (not in subfolders)
        try:
            files = [f for f in self.source_folder.iterdir() if f.is_file()]
        except PermissionError as e:
            self.stats['errors'].append(f"Permission denied: {e}")
            return self.stats
        
        self.stats['total_files'] = len(files)
        
        # Process each file
        for file_path in files:
            try:
                # Get file extension
                file_extension = file_path.suffix
                
                # Skip if no extension
                if not file_extension:
                    self.stats['skipped_files'] += 1
                    continue
                
                # Determine category
                category = self.get_file_category(file_extension)
                
                # Create destination path
                destination_folder = self.source_folder / category
                destination_path = destination_folder / file_path.name
                
                # Handle duplicate names
                counter = 1
                original_name = file_path.stem
                while destination_path.exists():
                    new_name = f"{original_name}_{counter}{file_extension}"
                    destination_path = destination_folder / new_name
                    counter += 1
                
                # Move the file
                shutil.move(str(file_path), str(destination_path))
                
                # Update statistics
                self.stats['organized_files'] += 1
                self.stats['files_by_category'][category] = \
                    self.stats['files_by_category'].get(category, 0) + 1
                
                print(f"Moved: {file_path.name} → {category}/")
                
            except Exception as e:
                self.stats['errors'].append(f"Error moving {file_path.name}: {e}")
                self.stats['skipped_files'] += 1
        
        print(f"\n✅ Organization complete!")
        print(f"Files organized: {self.stats['organized_files']}/{self.stats['total_files']}")
        
        return self.stats