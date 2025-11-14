"""
Build script to create a standalone executable using PyInstaller
Run this script to generate a distributable .exe file
"""
import PyInstaller.__main__
import os
import sys

def build_exe():
    """Build the executable"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    script_path = os.path.join(script_dir, 'time_widget.py')
    config_path = os.path.join(script_dir, 'config.json')
    
    # Ensure config.json exists
    if not os.path.exists(config_path):
        # Create default config
        default_config = {
            "background_color": "#2b2b2b",
            "text_color": "#ffffff",
            "transparency": 0.85,
            "font_size": 32
        }
        import json
        with open(config_path, 'w') as f:
            json.dump(default_config, f, indent=4)
        print("Created default config.json")
    
    # PyInstaller options
    # Note: For onefile mode, config.json will be created at runtime in the same directory as the exe
    options = [
        script_path,
        '--name=TimeWidget',
        '--onefile',  # Create a single executable file
        '--windowed',  # No console window
        '--hidden-import=tkinter',
        '--hidden-import=json',
        '--hidden-import=tkinter.colorchooser',
        '--clean',  # Clean cache before building
    ]
    
    print("Building executable...")
    print("This may take a few minutes...")
    PyInstaller.__main__.run(options)
    print("\nBuild complete!")
    dist_path = os.path.join(script_dir, 'dist', 'TimeWidget.exe')
    if os.path.exists(dist_path):
        print(f"Executable created: {dist_path}")
        print(f"File size: {os.path.getsize(dist_path) / (1024*1024):.2f} MB")
    else:
        print("Warning: Executable not found in expected location")

if __name__ == '__main__':
    build_exe()

