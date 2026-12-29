# Python File Organiser

A command-line automation tool written in **Python 3** that tidies a messy folder (for example Downloads) by moving each file into a category subfolder based on its extension. No third-party packages — standard library only.

## Features
- Categories: Images, Documents, Audio, Video, Archives, Code and Others
- `--dry-run` preview mode that shows every planned move without touching files
- Duplicate-name handling: `report.pdf` becomes `report (1).pdf` instead of overwriting
- Subfolders are left untouched
- Clear summary report with counts per category
- Friendly error message and non-zero exit code for an invalid folder

## Requirements
- Python 3.9 or newer
- No dependencies to install

## Usage
```bash
git clone https://github.com/tushar-bhalerao-dev/python-file-organiser.git
cd python-file-organiser

# Preview first (recommended)
python organiser.py ~/Downloads --dry-run

# Organise for real
python organiser.py ~/Downloads
```

## Example output
```
Moved photo.jpg -> Images/photo.jpg
Moved resume.pdf -> Documents/resume.pdf
Moved song.mp3 -> Audio/song.mp3

Summary
-------
Audio: 1 file(s)
Documents: 1 file(s)
Images: 1 file(s)
Total: 3 file(s)
```

## How it works
- `pathlib.Path` handles cross-platform paths and extensions
- A dictionary maps each extension to its category for fast lookup
- `argparse` provides the command-line interface and `--help`
- `shutil.move` performs the file moves
- `collections.Counter` builds the summary report

## Author
**Tushar Nitin Bhalerao** — Frontend Developer (HTML5, CSS3, JavaScript, React) with manual QA experience, actively building Python skills. Based in Pune, India.
