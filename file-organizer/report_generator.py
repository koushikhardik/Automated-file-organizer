from datetime import datetime
from pathlib import Path

class ReportGenerator:
    """Generate reports for file organization operations"""
    
    def __init__(self):
        self.report_folder = Path("reports")
        self.report_folder.mkdir(exist_ok=True)
    
    def format_size(self, bytes_size):
        """Convert bytes to human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.2f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.2f} TB"
    
    def generate_organization_report(self, stats, output_format='txt'):
        """Generate report for file organization"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'txt':
            return self._generate_txt_report(stats, timestamp, 'organization')
        elif output_format == 'html':
            return self._generate_html_report(stats, timestamp, 'organization')
    
    def generate_duplicate_report(self, duplicates, stats, output_format='txt'):
        """Generate report for duplicate files"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        if output_format == 'txt':
            return self._generate_duplicate_txt_report(duplicates, stats, timestamp)
        elif output_format == 'html':
            return self._generate_duplicate_html_report(duplicates, stats, timestamp)
    
    def _generate_txt_report(self, stats, timestamp, report_type):
        """Generate text format report"""
        filename = self.report_folder / f"{report_type}_report_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write(f"FILE ORGANIZATION REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Total Files Found: {stats.get('total_files', 0)}\n")
            f.write(f"Files Organized: {stats.get('organized_files', 0)}\n")
            f.write(f"Files Skipped: {stats.get('skipped_files', 0)}\n\n")
            
            f.write("Files by Category:\n")
            f.write("-" * 40 + "\n")
            for category, count in stats.get('files_by_category', {}).items():
                f.write(f"  {category:<20}: {count:>5} files\n")
            
            if stats.get('errors'):
                f.write("\n" + "=" * 60 + "\n")
                f.write("ERRORS:\n")
                f.write("-" * 40 + "\n")
                for error in stats['errors']:
                    f.write(f"  • {error}\n")
        
        print(f"✅ Report saved: {filename}")
        return str(filename)
    
    def _generate_duplicate_txt_report(self, duplicates, stats, timestamp):
        """Generate text report for duplicates"""
        filename = self.report_folder / f"duplicate_report_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write(f"DUPLICATE FILES REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            
            f.write(f"Total Files Scanned: {stats['total_files_scanned']}\n")
            f.write(f"Unique Files: {stats['unique_files']}\n")
            f.write(f"Duplicate Files: {stats['duplicate_files']}\n")
            f.write(f"Space Wasted: {self.format_size(stats['space_wasted'])}\n\n")
            
            if duplicates:
                f.write("=" * 60 + "\n")
                f.write("DUPLICATE FILE GROUPS:\n")
                f.write("=" * 60 + "\n\n")
                
                for idx, (file_hash, dup_info) in enumerate(duplicates.items(), 1):
                    f.write(f"Group {idx}:\n")
                    f.write(f"  Count: {dup_info['count']} copies\n")
                    f.write(f"  Size: {self.format_size(dup_info['size'])} each\n")
                    f.write(f"  Wasted: {self.format_size(dup_info['wasted_space'])}\n")
                    f.write(f"  Files:\n")
                    for file_path in dup_info['files']:
                        f.write(f"    • {file_path}\n")
                    f.write("\n")
        
        print(f"✅ Report saved: {filename}")
        return str(filename)
    