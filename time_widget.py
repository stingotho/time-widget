import tkinter as tk
from datetime import datetime
import json
import os
import sys
from tkinter import colorchooser

class TimeWidget:
    def __init__(self):
        # Handle config file path for both development and packaged executable
        if getattr(sys, 'frozen', False):
            # Running as compiled executable
            application_path = os.path.dirname(sys.executable)
        else:
            # Running as script
            application_path = os.path.dirname(os.path.abspath(__file__))
        
        self.config_file = os.path.join(application_path, 'config.json')
        self.load_config()
        
        self.root = tk.Tk()
        self.root.title("Time Widget")
        
        # Remove window decorations
        self.root.overrideredirect(True)
        
        # Set transparency
        self.root.attributes('-alpha', self.config['transparency'])
        
        # Always on top
        self.root.attributes('-topmost', True)
        
        # Make window background
        self.root.configure(bg=self.config['background_color'])
        
        # Variables for dragging
        self.start_x = 0
        self.start_y = 0
        
        # Create main frame
        self.frame = tk.Frame(
            self.root,
            bg=self.config['background_color'],
            padx=20,
            pady=15,
            relief='flat'
        )
        self.frame.pack()
        
        # Time label with modern styling
        self.time_label = tk.Label(
            self.frame,
            font=('Segoe UI', self.config['font_size'], 'bold'),
            fg=self.config['text_color'],
            bg=self.config['background_color'],
            text=''
        )
        self.time_label.pack()
        
        # Bind mouse events for dragging
        self.frame.bind('<Button-1>', self.start_drag)
        self.frame.bind('<B1-Motion>', self.on_drag)
        self.time_label.bind('<Button-1>', self.start_drag)
        self.time_label.bind('<B1-Motion>', self.on_drag)
        
        # Bind right-click for context menu
        self.frame.bind('<Button-3>', self.show_context_menu)
        self.time_label.bind('<Button-3>', self.show_context_menu)
        self.root.bind('<Button-3>', self.show_context_menu)
        
        # Update time immediately and then every second
        self.update_time()
        
        # Position window in top-right corner
        self.position_window()
    
    def load_config(self):
        """Load configuration from JSON file"""
        default_config = {
            "background_color": "#2b2b2b",
            "text_color": "#ffffff",
            "transparency": 0.85,
            "font_size": 32
        }
        
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
                    # Merge with defaults to ensure all keys exist
                    for key in default_config:
                        if key not in self.config:
                            self.config[key] = default_config[key]
            except:
                self.config = default_config
        else:
            self.config = default_config
            self.save_config()
    
    def save_config(self):
        """Save configuration to JSON file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def show_context_menu(self, event):
        """Show right-click context menu"""
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label="Settings", command=self.open_settings)
        menu.add_separator()
        menu.add_command(label="Exit", command=self.root.quit)
        try:
            menu.tk_popup(event.x_root, event.y_root)
        finally:
            menu.grab_release()
    
    def open_settings(self):
        """Open settings window for customization"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Widget Settings")
        settings_window.geometry("400x350")
        settings_window.resizable(False, False)
        settings_window.attributes('-topmost', True)
        
        # Center the settings window
        settings_window.update_idletasks()
        x = (settings_window.winfo_screenwidth() // 2) - (settings_window.winfo_width() // 2)
        y = (settings_window.winfo_screenheight() // 2) - (settings_window.winfo_height() // 2)
        settings_window.geometry(f"+{x}+{y}")
        
        # Background color
        tk.Label(settings_window, text="Background Color:", font=('Segoe UI', 10)).pack(pady=10)
        bg_frame = tk.Frame(settings_window)
        bg_frame.pack()
        bg_color_display = tk.Label(bg_frame, bg=self.config['background_color'], width=10, height=2, relief='solid', borderwidth=2)
        bg_color_display.pack(side=tk.LEFT, padx=5)
        tk.Button(bg_frame, text="Choose Color", command=lambda: self.choose_color('background_color', bg_color_display)).pack(side=tk.LEFT, padx=5)
        
        # Text color
        tk.Label(settings_window, text="Text Color:", font=('Segoe UI', 10)).pack(pady=10)
        text_frame = tk.Frame(settings_window)
        text_frame.pack()
        text_color_display = tk.Label(text_frame, bg=self.config['text_color'], width=10, height=2, relief='solid', borderwidth=2)
        text_color_display.pack(side=tk.LEFT, padx=5)
        tk.Button(text_frame, text="Choose Color", command=lambda: self.choose_color('text_color', text_color_display)).pack(side=tk.LEFT, padx=5)
        
        # Transparency
        tk.Label(settings_window, text=f"Transparency: {int(self.config['transparency'] * 100)}%", font=('Segoe UI', 10)).pack(pady=10)
        transparency_var = tk.DoubleVar(value=self.config['transparency'])
        transparency_label = tk.Label(settings_window, text=f"{int(self.config['transparency'] * 100)}%", font=('Segoe UI', 9))
        transparency_label.pack()
        transparency_scale = tk.Scale(settings_window, from_=0.1, to=1.0, resolution=0.05, orient=tk.HORIZONTAL, 
                                      variable=transparency_var, 
                                      command=lambda v: transparency_label.config(text=f"{int(float(v) * 100)}%"))
        transparency_scale.pack(pady=5)
        
        # Font size
        tk.Label(settings_window, text="Font Size:", font=('Segoe UI', 10)).pack(pady=10)
        font_size_var = tk.IntVar(value=self.config['font_size'])
        font_size_scale = tk.Scale(settings_window, from_=16, to=64, resolution=2, orient=tk.HORIZONTAL, variable=font_size_var)
        font_size_scale.pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(settings_window)
        button_frame.pack(pady=20)
        
        def apply_settings():
            self.config['transparency'] = transparency_var.get()
            self.config['font_size'] = font_size_var.get()
            self.save_config()
            self.apply_colors()
            settings_window.destroy()
        
        tk.Button(button_frame, text="Apply", command=apply_settings, width=10, bg='#4CAF50', fg='white', font=('Segoe UI', 9, 'bold')).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Cancel", command=settings_window.destroy, width=10, font=('Segoe UI', 9)).pack(side=tk.LEFT, padx=5)
    
    def choose_color(self, color_type, display_label):
        """Open color chooser dialog"""
        color = colorchooser.askcolor(title=f"Choose {color_type.replace('_', ' ').title()}")
        if color[1]:  # If a color was selected
            self.config[color_type] = color[1]
            display_label.config(bg=color[1])
    
    def apply_colors(self):
        """Apply color and style changes to the widget"""
        self.root.attributes('-alpha', self.config['transparency'])
        self.root.configure(bg=self.config['background_color'])
        self.frame.configure(bg=self.config['background_color'])
        self.time_label.configure(
            bg=self.config['background_color'],
            fg=self.config['text_color'],
            font=('Segoe UI', self.config['font_size'], 'bold')
        )
    
    def start_drag(self, event):
        """Record the starting position of the drag"""
        self.start_x = event.x_root
        self.start_y = event.y_root
    
    def on_drag(self, event):
        """Handle window dragging"""
        x = self.root.winfo_x() + event.x_root - self.start_x
        y = self.root.winfo_y() + event.y_root - self.start_y
        self.root.geometry(f'+{x}+{y}')
        self.start_x = event.x_root
        self.start_y = event.y_root
    
    def update_time(self):
        """Update the time display"""
        current_time = datetime.now().strftime('%I:%M:%S %p')
        self.time_label.config(text=current_time)
        self.root.after(1000, self.update_time)
    
    def position_window(self):
        """Position window in top-right corner"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        
        # Get screen dimensions
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        
        # Position in top-right with some margin
        x = screen_width - width - 20
        y = 20
        
        self.root.geometry(f'+{x}+{y}')
    
    def run(self):
        """Start the widget"""
        self.root.mainloop()

if __name__ == '__main__':
    try:
        widget = TimeWidget()
        widget.run()
    except KeyboardInterrupt:
        pass

