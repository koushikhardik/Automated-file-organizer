# 📁 Automated File Organizer

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Code Style](https://img.shields.io/badge/code%20style-clean-brightgreen)](https://github.com/yourusername/file-organizer-pro)

> An intelligent Python application that automatically organizes files by type and detects duplicates using hash-based comparison.

## 🎯 Project Overview

File Organizer Pro is a desktop utility designed to solve the common problem of messy file systems. It automatically categorizes files into organized folders and identifies duplicate files that waste storage space, using industry-standard MD5 hashing for accurate content comparison.

**Built for**: Software Trainee position at Excel Global Solutions  
**Focus**: Demonstrating Python proficiency, algorithmic thinking, and practical problem-solving

---

## ✨ Features

### 🗂️ Automatic File Organization
- Scans folders and categorizes files by extension
- Creates organized folders: Documents, Images, Videos, Audio, Code, Archives, Executables
- Handles duplicate filenames intelligently (adds numbered suffixes)
- Processes files recursively through subdirectories
- Robust error handling for locked/protected files

### 🔍 Duplicate Detection
- **Hash-based comparison**: Uses MD5 algorithm to compare file contents
- **Detects duplicates with different names**: Finds `report.pdf` and `final_report.pdf` if content matches
- **Cross-folder detection**: Identifies duplicates across different directories
- **Storage analytics**: Calculates exact wasted space from duplicates
- **Batch deletion**: Safely removes duplicates while keeping one copy

### 📊 Reporting System
- **Dual format support**: TXT (plain text) and HTML (styled web view)
- **Organization reports**: Summary of files moved, categories breakdown, error logs
- **Duplicate reports**: Detailed groups of duplicate files with size metrics
- **Timestamped filenames**: Prevents report overwrites, maintains history

### 🖥️ Dual Interface
- **Command-line version**: Fast, scriptable, clear logic flow
- **GUI version (Tkinter)**: User-friendly visual interface with real-time console output

---

## 🛠️ Technical Implementation

### Architecture
file-organizer-pro/
├── file_organizer.py      # Core organization logic (150 lines)
├── duplicate_finder.py    # Hash-based duplicate detection (180 lines)
├── report_generator.py    # TXT/HTML report generation (200 lines)
├── main.py               # Command-line interface
├── gui.py                # Tkinter GUI interface
└── reports/              # Auto-generated reports folder
### Algorithms & Techniques

**File Organization**
- Extension-based categorization using dictionary mapping
- Path manipulation with `pathlib` for OS independence
- Collision handling with iterative naming (`file_1.pdf`, `file_2.pdf`)

**Duplicate Detection**
```python
Algorithm: Hash-based content comparison
1. For each file:
   - Read in 8KB chunks (memory efficient)
   - Calculate MD5 hash of content
   - Store in hashmap: {hash: [file_paths]}
2. Groups with len > 1 = duplicates
3. Space wasted = file_size × (count - 1)
Why MD5?
Fast computation (2GB file in ~1 second)
Reliable collision detection for file comparison
Standard library support (no dependencies)
Error Handling
Permission errors (locked files)
File-in-use scenarios
Invalid paths
Corrupted files
Graceful degradation (continues on error)
🚀 Installation & Usage
Prerequisites
Python 3.7 or higher (uses only standard library)
Quick Start
Clone the repository
git clone https://github.com/yourusername/file-organizer-pro.git
cd file-organizer-pro
Run Command-Line Version
python main.py
Run GUI Version
python gui.py
📖 Usage Examples
Command-Line Interface
============================================================
FILE ORGANIZER PRO
============================================================

Enter folder path to organize: C:/Users/John/Downloads

============================================================
What would you like to do?
1. Organize Files
2. Find Duplicates
3. Delete Duplicates
4. Generate Organization Report
5. Generate Duplicate Report
6. Exit
============================================================

Enter choice (1-6): 2

🔍 Scanning for duplicates...

✅ Found 23 duplicates
Space wasted: 45.67 MB
GUI Interface
Click "Select Folder" → Choose folder to organize
Click "Organize Files" → Files automatically sorted
Click "Find Duplicates" → View duplicate analysis
Click "Generate Report" → Save detailed report
📊 Sample Output
Organization Report (TXT)
============================================================
FILE ORGANIZATION REPORT
Generated: 2025-01-31 14:30:25
============================================================

Total Files Found: 150
Files Organized: 142
Files Skipped: 8

Files by Category:
----------------------------------------
  Documents          :    56 files
  Images             :    34 files
  Videos             :    12 files
  Code               :    23 files
  Archives           :    11 files
  Audio              :     6 files
Duplicate Report (TXT)
============================================================
DUPLICATE FILES REPORT
Generated: 2025-01-31 14:35:10
============================================================

Total Files Scanned: 150
Unique Files: 127
Duplicate Files: 23
Space Wasted: 45.67 MB

============================================================
DUPLICATE FILE GROUPS:
============================================================

Group 1:
  Count: 3 copies
  Size: 8.50 MB each
  Wasted: 17.00 MB
  Files:
    • C:/Downloads/setup.exe
    • C:/Downloads/setup (1).exe
    • C:/Backup/setup.exe
🧪 Testing
Create Test Environment
python test_reports.py
This creates sample files and generates test reports to verify functionality.
Test Cases Covered
✅ Files with various extensions
✅ Duplicate files with different names
✅ Files in nested subdirectories
✅ Permission errors
✅ Large file handling (chunked reading)
✅ Report generation accuracy

🎓 Learning Outcomes
This project demonstrates proficiency in:
File I/O Operations: Reading, writing, moving files with proper error handling
Hash Algorithms: Understanding and implementing MD5 for content comparison
Data Structures: Dictionary mappings, nested structures, list comprehensions
Object-Oriented Design: Classes with clear responsibilities, reusable components
GUI Development: Tkinter layout, event handling, threading for responsiveness
Algorithm Efficiency: Chunked file reading, memory-conscious design
Professional Practices: Documentation, error handling, modular code

🔮 Future Enhancements
[ ] Scheduled automation with cron/Task Scheduler
[ ] Cloud storage integration (Google Drive, Dropbox)
[ ] Custom category rules (user-defined file types)
[ ] File preview before deletion
[ ] Undo functionality for organization
[ ] Multi-language support
[ ] Progress bars for large operations
[ ] Configuration file for persistent settings
[ ] Web interface with Flask/Streamlit
📝 License
MIT License - feel free to use for learning or personal projects.

👤 Author
Koushik Khandyana
