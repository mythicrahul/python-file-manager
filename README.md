# Python File Manager

A lightweight, interactive command-line tool written in Python to help manage files and directories. This script provides an easy-to-use menu for performing basic file operations without needing a graphical interface.

## Features

* **Show Files**: List all files within a specified directory (defaults to the current directory).
* **Create Files**: Easily generate empty Text (.txt), DAT (.dat), or CSV (.csv) files.
* **Organize Files**: Automatically sort and move files within a directory into sub-folders based on their file extensions.
* **Move Files**: Relocate a specific file from a source path to a target directory.

## Prerequisites

* Python 3.x installed on your system.
* No external libraries are required. The script exclusively relies on Python's built-in `os` and `shutil` modules.

## Getting Started

1. Clone this repository or download the script directly to your local machine.
2. Open your terminal or command prompt.
3. Navigate to the directory where the script is located.
4. Execute the script using Python:

   ```bash
   python file-manager.py