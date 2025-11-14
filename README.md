# Windows 11 Time Widget

A simple, elegant desktop time widget for Windows 11 that displays the current time in 12-hour format with AM/PM. Fully customizable with an easy-to-use settings interface.

## Features

- **Always On Top**: Stays visible above all other windows
- **Draggable**: Click and drag anywhere on the widget to reposition it
- **Transparent Background**: Adjustable transparency that blends with your desktop
- **Color Customization**: Customize background and text colors via settings
- **Font Size Control**: Adjustable font size (16-64px)
- **Modern Styling**: Clean, readable display with a modern font
- **Real-time Updates**: Updates every second to show the current time
- **Easy Settings**: Right-click to access settings menu
- **Standalone Executable**: No Python installation needed - just download and run!

## Installation

### Option 1: Using the Executable (Recommended - No Python Required)

1. Download `TimeWidget.exe` from the releases
2. Double-click to run - that's it!
3. The widget will appear on your desktop

### Option 2: Running from Source

1. Ensure Python 3.x is installed on your system
2. Download or clone this repository
3. No additional packages are required - tkinter comes with Python
4. Run: `python time_widget.py`

## Usage

### Starting the Widget

- **Executable**: Simply double-click `TimeWidget.exe`
- **From Source**: Run `python time_widget.py` in a terminal

The widget will appear in the top-right corner of your screen. You can drag it to any position you prefer.

### Customizing Colors and Settings

1. **Right-click** anywhere on the widget
2. Select **"Settings"** from the context menu
3. Customize:
   - **Background Color**: Click "Choose Color" to pick a background color
   - **Text Color**: Click "Choose Color" to pick a text color
   - **Transparency**: Use the slider to adjust opacity (10% to 100%)
   - **Font Size**: Use the slider to adjust size (16px to 64px)
4. Click **"Apply"** to save changes

Your settings are automatically saved to `config.json` and will persist between sessions.

### Closing the Widget

- **Right-click** on the widget and select **"Exit"**
- Or use Task Manager to end the process

## Building the Executable (For Developers)

If you want to build your own executable:

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```

2. Run the build script:
   ```bash
   build.bat
   ```
   Or manually:
   ```bash
   python build_exe.py
   ```

3. The executable will be in the `dist` folder

## Project Structure

```
time-widget/
├── time_widget.py      # Main application
├── config.json         # Configuration file (auto-generated)
├── build_exe.py        # Build script for creating .exe
├── build.bat           # Windows batch file for building
├── requirements.txt    # Python dependencies
├── README.md           # This file
└── LICENSE             # MIT License
```

## Customization via Config File

Advanced users can directly edit `config.json`:

```json
{
    "background_color": "#2b2b2b",
    "text_color": "#ffffff",
    "transparency": 0.85,
    "font_size": 32
}
```

- Colors use hex format (e.g., `#FF0000` for red)
- Transparency ranges from 0.1 to 1.0
- Font size ranges from 16 to 64

## Contributing

This is an open-source project! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Share with others

## License

MIT License - Free to use, modify, and distribute. See LICENSE file for details.

