import os
import hashlib
from pathlib import Path
from collections import defaultdict

class DuplicateFinder:
    """Finds duplicate files using hash comparison"""
    
    def __init__(self, folder_path):
        """Initialize with folder to scan"""
        self.folder_path = Path(folder_path)
        self.duplicates = {}
        self.stats = {
            'total_files_scanned': 0,
            'duplicate_files': 0,
            'space_wasted': 0,
            'unique_files': 0
        }
    
    def calculate_file_hash(self, file_path, chunk_size=8192):
        """Calculate MD5 hash of a file"""
        hasher = hashlib.md5()
        
        try:
            with open(file_path, 'rb') as f:
                while True:
                    chunk = f.read(chunk_size)
                    if not chunk:
                        break
                    hasher.update(chunk)
            
            return hasher.hexdigest()
        
        except Exception as e:
            print(f"Error hashing {file_path}: {e}")
            return None
    
    def get_file_size(self, file_path):
        """Get file size in bytes"""
        try:
            return os.path.getsize(file_path)
        except:
            return 0
    
    def format_size(self, bytes_size):
        """Convert bytes to human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.2f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.2f} TB"
    
    def find_duplicates(self):
        """Scan folder and find duplicate files"""
        print(f"Scanning for duplicates in: {self.folder_path}")
        
        # Dictionary to store: hash -> [list of file paths]
        hash_map = defaultdict(list)
        
        # Scan all files recursively
        for file_path in self.folder_path.rglob('*'):
            if file_path.is_file():
                self.stats['total_files_scanned'] += 1
                
                # Calculate hash
                file_hash = self.calculate_file_hash(file_path)
                
                if file_hash:
                    hash_map[file_hash].append(file_path)
        
        # Find duplicates (hashes with multiple files)
        for file_hash, file_list in hash_map.items():
            if len(file_list) > 1:
                # Calculate wasted space (all duplicates except one)
                file_size = self.get_file_size(file_list[0])
                wasted_space = file_size * (len(file_list) - 1)
                
                self.duplicates[file_hash] = {
                    'files': file_list,
                    'count': len(file_list),
                    'size': file_size,
                    'wasted_space': wasted_space
                }
                
                self.stats['duplicate_files'] += len(file_list) - 1
                self.stats['space_wasted'] += wasted_space
        
        self.stats['unique_files'] = len(hash_map)
        
        print(f"\n✅ Scan complete!")
        print(f"Total files scanned: {self.stats['total_files_scanned']}")
        print(f"Duplicate files found: {self.stats['duplicate_files']}")
        print(f"Space wasted: {self.format_size(self.stats['space_wasted'])}")
        
        return self.duplicates, self.stats
    
    def delete_duplicates(self, keep_first=True):
        """Delete duplicate files, keeping one copy"""
        deleted_count = 0
        space_freed = 0
        
        for file_hash, dup_info in self.duplicates.items():
            files = dup_info['files']
            
            # Keep first file, delete rest
            files_to_delete = files[1:] if keep_first else files[:-1]
            
            for file_path in files_to_delete:
                try:
                    file_size = self.get_file_size(file_path)
                    os.remove(file_path)
                    deleted_count += 1
                    space_freed += file_size
                    print(f"Deleted: {file_path}")
                except Exception as e:
                    print(f"Error deleting {file_path}: {e}")
        
        print(f"\n✅ Deleted {deleted_count} duplicate files")
        print(f"Space freed: {self.format_size(space_freed)}")
        
        return deleted_count, space_freed