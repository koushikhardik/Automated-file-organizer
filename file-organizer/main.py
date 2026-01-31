"""
File Organizer Pro - Command Line Version
Simple demonstration of file organization and duplicate detection
"""

from file_organizer import FileOrganizer
from duplicate_finder import DuplicateFinder
from report_generator import ReportGenerator

def main():
    print("=" * 60)
    print("FILE ORGANIZER PRO")
    print("=" * 60)
    
    # Get folder from user
    folder = input("\nEnter folder path to organize: ").strip()
    
    # Store results for reporting
    last_organize_stats = None
    last_duplicate_stats = None
    last_duplicates = None
    
    # Menu
    while True:
        print("\n" + "=" * 60)
        print("What would you like to do?")
        print("1. Organize Files")
        print("2. Find Duplicates")
        print("3. Delete Duplicates")
        print("4. Generate Organization Report")
        print("5. Generate Duplicate Report")
        print("6. Exit")
        print("=" * 60)
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == '1':
            # Organize files
            print("\n🗂️  Organizing files...")
            organizer = FileOrganizer(folder)
            stats = organizer.organize()
            last_organize_stats = stats  # ← SAVE STATS
            print(f"\n✅ Done! Organized {stats['organized_files']} files")
            
        elif choice == '2':
            # Find duplicates
            print("\n🔍 Scanning for duplicates...")
            finder = DuplicateFinder(folder)
            duplicates, stats = finder.find_duplicates()
            
            # SAVE RESULTS
            last_duplicates = duplicates
            last_duplicate_stats = stats
            
            print(f"\n✅ Found {stats['duplicate_files']} duplicates")
            print(f"Space wasted: {finder.format_size(stats['space_wasted'])}")
            
        elif choice == '3':
            # Delete duplicates
            print("\n🗑️  Finding and deleting duplicates...")
            finder = DuplicateFinder(folder)
            duplicates, stats = finder.find_duplicates()
            
            if duplicates:
                confirm = input(f"\nDelete {stats['duplicate_files']} files? (yes/no): ")
                if confirm.lower() == 'yes':
                    deleted, freed = finder.delete_duplicates()
                    print(f"\n✅ Deleted {deleted} files")
                    print(f"Space freed: {finder.format_size(freed)}")
            else:
                print("\n✅ No duplicates found!")
                
        elif choice == '4':
            # Generate ORGANIZATION report
            print("\n📊 Generating organization report...")
            
            # Check if we have stats
            if last_organize_stats is None:
                print("⚠️  No organization data available!")
                print("Please run 'Organize Files' first (option 1)")
                continue
            
            report_gen = ReportGenerator()
            
            
            format_type = 'txt'
            
            # Generate with REAL stats
            report_file = report_gen.generate_organization_report(
                last_organize_stats,  # ← USE SAVED STATS
                format_type
            )
            print(f"\n✅ Report saved: {report_file}")
            
        elif choice == '5':
            # Generate DUPLICATE report
            print("\n📊 Generating duplicate report...")
            
            # Check if we have duplicate data
            if last_duplicates is None or last_duplicate_stats is None:
                print("⚠️  No duplicate scan data available!")
                print("Please run 'Find Duplicates' first (option 2)")
                continue
            
            report_gen = ReportGenerator()
            
            format_type ='txt'
            
            # Generate duplicate report
            report_file = report_gen.generate_duplicate_report(
                last_duplicates,       # ← USE SAVED DUPLICATES
                last_duplicate_stats,  # ← USE SAVED STATS
                format_type
            )
            print(f"\n✅ Report saved: {report_file}")
            
        elif choice == '6':
            print("\nGoodbye! 👋")
            break
        else:
            print("\n❌ Invalid choice!")

if __name__ == "__main__":
    main()
