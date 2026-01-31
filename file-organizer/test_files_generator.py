# quick_test.py - Run this to create test files
from pathlib import Path

test_folder = Path("test_files")
test_folder.mkdir(exist_ok=True)

# Create some test files
(test_folder / "document1.pdf").write_text("PDF content here")
(test_folder / "document2.pdf").write_text("PDF content here")  # Duplicate
(test_folder / "photo.jpg").write_text("Image data")
(test_folder / "video.mp4").write_text("Video data")
(test_folder / "code.py").write_text("print('hello')")

print("✅ Test files created in 'test_files' folder")