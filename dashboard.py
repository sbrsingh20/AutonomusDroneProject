"""
Autonomous Heavy-Lift Drone Dashboard
Payload Capacity: Up to 250 KG
"""

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import random
import math

class DroneDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Autonomous Heavy-Lift Drone Dashboard - 250KG Payload")
        self.root.geometry("1400x900")
        self.root.configure(bg='#1a1a2e')
        
        # Drone State Variables
        self.drone_data = {
            # Flight Parameters
            'altitude': 0.0,  # meters
            'ground_speed': 0.0,  # km/h
            'vertical_speed': 0.0,  # m/s
            'heading': 0.0,  # degrees
            'pitch': 0.0,  # degrees
            'roll': 0.0,  # degrees
            'yaw': 0.0,  # degrees
            
            # Position
            'latitude': 28.6139,
            'longitude': 77.2090,
            'gps_satellites': 12,
            'gps_accuracy': 0.5,  # meters
            
            # Battery & Power
            'battery_percentage': 100.0,
            'battery_voltage': 52.0,  # Volts
            'battery_current': 0.0,  # Amps
            'battery_temp': 25.0,  # Celsius
            'estimated_flight_time': 45,  # minutes
            'power_consumption': 0.0,  # Watts
            
            # Payload
            'payload_weight': 0.0,  # kg
            'max_payload': 250.0,  # kg
            'payload_secured': True,
            'payload_temp': 22.0,  # Celsius (for temp-sensitive cargo)
            'center_of_gravity': 'Optimal',
            
            # Motors (8 motors for heavy-lift)
            'motor_rpm': [0, 0, 0, 0, 0, 0, 0, 0],
            'motor_temp': [25, 25, 25, 25, 25, 25, 25, 25],
            'motor_health': [100, 100, 100, 100, 100, 100, 100, 100],
            
            # Environmental
            'wind_speed': 0.0,  # km/h
            'wind_direction': 0,  # degrees
            'air_temp': 25.0,  # Celsius
            'humidity': 50.0,  # %
            'air_pressure': 1013.25,  # hPa
            'visibility': 10.0,  # km
            
            # Navigation
            'flight_mode': 'STANDBY',
            'mission_status': 'Not Started',
            'waypoints_total': 0,
            'waypoints_completed': 0,
            'distance_to_dest': 0.0,  # km
            'eta': 'N/A',
            'home_distance': 0.0,  # km
            
            # Safety
            'obstacle_front': 100.0,  # meters
            'obstacle_back': 100.0,
            'obstacle_left': 100.0,
            'obstacle_right': 100.0,
            'obstacle_above': 100.0,
            'obstacle_below': 100.0,
            'geofence_status': 'Within Bounds',
            'airspace_clear': True,
            
            # Communication
            'signal_strength': 100,  # %
            'data_link': 'Connected',
            'latency': 15,  # ms
            'telemetry_rate': 10,  # Hz
        }
        
        self.is_flying = False
        self.create_dashboard()
        self.update_dashboard()
        
    def create_dashboard(self):
        # Main container
        main_frame = tk.Frame(self.root, bg='#1a1a2e')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        self.create_header(main_frame)
        
        # Content area with scrollable canvas
        content_frame = tk.Frame(main_frame, bg='#1a1a2e')
        content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Left Panel - Flight & Navigation
        left_panel = tk.Frame(content_frame, bg='#1a1a2e', width=340)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=5)
        left_panel.pack_propagate(False)
        
        self.create_flight_panel(left_panel)
        self.create_navigation_panel(left_panel)
        
        # Center Panel - Main Display
        center_panel = tk.Frame(content_frame, bg='#1a1a2e')
        center_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.create_attitude_indicator(center_panel)
        self.create_motor_status(center_panel)
        self.create_control_panel(center_panel)
        
        # Right Panel - Systems & Safety
        right_panel = tk.Frame(content_frame, bg='#1a1a2e', width=340)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y, padx=5)
        right_panel.pack_propagate(False)
        
        self.create_battery_panel(right_panel)
        self.create_payload_panel(right_panel)
        self.create_safety_panel(right_panel)
        self.create_environmental_panel(right_panel)
        
    def create_header(self, parent):
        header_frame = tk.Frame(parent, bg='#16213e', height=60)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)
        
        # Title
        title_label = tk.Label(header_frame, text="🚁 AUTONOMOUS HEAVY-LIFT DRONE CONTROL CENTER",
                              font=('Segoe UI', 16, 'bold'), fg='#00ff88', bg='#16213e')
        title_label.pack(side=tk.LEFT, padx=20, pady=15)
        
        # Status indicators
        status_frame = tk.Frame(header_frame, bg='#16213e')
        status_frame.pack(side=tk.RIGHT, padx=20)
        
        self.flight_mode_label = tk.Label(status_frame, text="MODE: STANDBY",
                                          font=('Segoe UI', 11, 'bold'), fg='#ffd700', bg='#16213e')
        self.flight_mode_label.pack(side=tk.LEFT, padx=15)
        
        self.connection_label = tk.Label(status_frame, text="● CONNECTED",
                                         font=('Segoe UI', 11, 'bold'), fg='#00ff88', bg='#16213e')
        self.connection_label.pack(side=tk.LEFT, padx=15)
        
        self.time_label = tk.Label(status_frame, text="",
                                   font=('Segoe UI', 11), fg='#ffffff', bg='#16213e')
        self.time_label.pack(side=tk.LEFT, padx=15)
        
    def create_panel_frame(self, parent, title, height=None):
        frame = tk.LabelFrame(parent, text=title, font=('Segoe UI', 10, 'bold'),
                             fg='#00d4ff', bg='#16213e', bd=2, relief=tk.GROOVE)
        if height:
            frame.configure(height=height)
            frame.pack_propagate(False)
        frame.pack(fill=tk.X, pady=5, padx=2)
        return frame
        
    def create_flight_panel(self, parent):
        frame = self.create_panel_frame(parent, "📊 FLIGHT PARAMETERS")
        
        params = [
            ('Altitude', 'altitude', 'm'),
            ('Ground Speed', 'ground_speed', 'km/h'),
            ('Vertical Speed', 'vertical_speed', 'm/s'),
            ('Heading', 'heading', '°'),
        ]
        
        self.flight_labels = {}
        for name, key, unit in params:
            row = tk.Frame(frame, bg='#16213e')
            row.pack(fill=tk.X, padx=10, pady=3)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa', 
                    bg='#16213e', width=15, anchor='w').pack(side=tk.LEFT)
            
            self.flight_labels[key] = tk.Label(row, text=f"0.0 {unit}",
                                               font=('Consolas', 11, 'bold'),
                                               fg='#00ff88', bg='#16213e')
            self.flight_labels[key].pack(side=tk.RIGHT)
            
        # GPS Info
        gps_frame = tk.Frame(frame, bg='#16213e')
        gps_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(gps_frame, text="GPS", font=('Segoe UI', 9), fg='#aaaaaa',
                bg='#16213e').pack(side=tk.LEFT)
        
        self.gps_label = tk.Label(gps_frame, text="12 SAT | 0.5m",
                                  font=('Consolas', 10), fg='#00ff88', bg='#16213e')
        self.gps_label.pack(side=tk.RIGHT)
        
        # Coordinates
        coord_frame = tk.Frame(frame, bg='#16213e')
        coord_frame.pack(fill=tk.X, padx=10, pady=3)
        
        self.coord_label = tk.Label(coord_frame, text="LAT: 28.6139° | LON: 77.2090°",
                                    font=('Consolas', 9), fg='#ffd700', bg='#16213e')
        self.coord_label.pack()
        
    def create_navigation_panel(self, parent):
        frame = self.create_panel_frame(parent, "🧭 NAVIGATION & MISSION")
        
        nav_params = [
            ('Mission Status', 'mission_status'),
            ('Waypoints', 'waypoints'),
            ('Distance to Dest', 'distance'),
            ('ETA', 'eta'),
            ('Home Distance', 'home'),
            ('Geofence', 'geofence'),
        ]
        
        self.nav_labels = {}
        for name, key in nav_params:
            row = tk.Frame(frame, bg='#16213e')
            row.pack(fill=tk.X, padx=10, pady=3)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e', width=15, anchor='w').pack(side=tk.LEFT)
            
            self.nav_labels[key] = tk.Label(row, text="--",
                                            font=('Consolas', 10, 'bold'),
                                            fg='#00d4ff', bg='#16213e')
            self.nav_labels[key].pack(side=tk.RIGHT)
            
    def create_attitude_indicator(self, parent):
        frame = self.create_panel_frame(parent, "🎯 ATTITUDE & ORIENTATION", height=200)
        
        # Canvas for attitude display
        self.attitude_canvas = tk.Canvas(frame, width=300, height=150,
                                         bg='#0a0a1a', highlightthickness=0)
        self.attitude_canvas.pack(pady=10)
        
        # Attitude values
        attitude_frame = tk.Frame(frame, bg='#16213e')
        attitude_frame.pack(fill=tk.X, padx=10)
        
        self.attitude_labels = {}
        for name in ['Pitch', 'Roll', 'Yaw']:
            col = tk.Frame(attitude_frame, bg='#16213e')
            col.pack(side=tk.LEFT, expand=True)
            
            tk.Label(col, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e').pack()
            self.attitude_labels[name.lower()] = tk.Label(col, text="0.0°",
                                                          font=('Consolas', 12, 'bold'),
                                                          fg='#ff6b6b', bg='#16213e')
            self.attitude_labels[name.lower()].pack()
            
    def create_motor_status(self, parent):
        frame = self.create_panel_frame(parent, "⚙️ MOTOR STATUS (8 Motors - Octocopter)", height=180)
        
        motor_frame = tk.Frame(frame, bg='#16213e')
        motor_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        self.motor_bars = []
        self.motor_labels = []
        
        for i in range(8):
            col = tk.Frame(motor_frame, bg='#16213e')
            col.pack(side=tk.LEFT, expand=True, padx=2)
            
            tk.Label(col, text=f"M{i+1}", font=('Segoe UI', 8), fg='#aaaaaa',
                    bg='#16213e').pack()
            
            # Progress bar for RPM
            bar = ttk.Progressbar(col, length=80, mode='determinate',
                                 orient=tk.VERTICAL, maximum=100)
            bar.pack(pady=5)
            self.motor_bars.append(bar)
            
            # Temperature and health
            label = tk.Label(col, text="25°C\n100%", font=('Consolas', 8),
                            fg='#00ff88', bg='#16213e')
            label.pack()
            self.motor_labels.append(label)
            
    def create_control_panel(self, parent):
        frame = self.create_panel_frame(parent, "🎮 CONTROL PANEL", height=180)
        
        # Flight mode buttons
        mode_frame = tk.Frame(frame, bg='#16213e')
        mode_frame.pack(fill=tk.X, padx=10, pady=10)
        
        modes = [
            ('ARM', '#ff6b6b', self.arm_drone),
            ('TAKEOFF', '#ffd700', self.takeoff),
            ('LAND', '#00d4ff', self.land),
            ('RTH', '#ff9500', self.return_home),
            ('HOLD', '#9b59b6', self.hold_position),
            ('DISARM', '#e74c3c', self.disarm_drone),
        ]
        
        for text, color, command in modes:
            btn = tk.Button(mode_frame, text=text, font=('Segoe UI', 9, 'bold'),
                           fg='white', bg=color, width=8, height=2,
                           command=command, relief=tk.RAISED, bd=2)
            btn.pack(side=tk.LEFT, padx=3)
            
        # Emergency button
        emergency_frame = tk.Frame(frame, bg='#16213e')
        emergency_frame.pack(fill=tk.X, padx=10, pady=5)
        
        emergency_btn = tk.Button(emergency_frame, text="⚠️ EMERGENCY STOP ⚠️",
                                  font=('Segoe UI', 12, 'bold'), fg='white',
                                  bg='#ff0000', height=2, command=self.emergency_stop)
        emergency_btn.pack(fill=tk.X)
        
        # Communication status
        comm_frame = tk.Frame(frame, bg='#16213e')
        comm_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.signal_label = tk.Label(comm_frame, text="📶 Signal: 100% | Latency: 15ms",
                                     font=('Consolas', 10), fg='#00ff88', bg='#16213e')
        self.signal_label.pack()
        
    def create_battery_panel(self, parent):
        frame = self.create_panel_frame(parent, "🔋 POWER SYSTEM")
        
        # Battery percentage with progress bar
        bat_visual = tk.Frame(frame, bg='#16213e')
        bat_visual.pack(fill=tk.X, padx=10, pady=5)
        
        self.battery_bar = ttk.Progressbar(bat_visual, length=280, mode='determinate',
                                           maximum=100, value=100)
        self.battery_bar.pack()
        
        self.battery_percent_label = tk.Label(bat_visual, text="100%",
                                              font=('Segoe UI', 20, 'bold'),
                                              fg='#00ff88', bg='#16213e')
        self.battery_percent_label.pack()
        
        # Battery details
        bat_params = [
            ('Voltage', 'voltage', 'V'),
            ('Current', 'current', 'A'),
            ('Temperature', 'bat_temp', '°C'),
            ('Power', 'power', 'W'),
            ('Est. Flight Time', 'flight_time', 'min'),
        ]
        
        self.battery_labels = {}
        for name, key, unit in bat_params:
            row = tk.Frame(frame, bg='#16213e')
            row.pack(fill=tk.X, padx=10, pady=2)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e', width=15, anchor='w').pack(side=tk.LEFT)
            
            self.battery_labels[key] = tk.Label(row, text=f"-- {unit}",
                                                font=('Consolas', 10),
                                                fg='#00ff88', bg='#16213e')
            self.battery_labels[key].pack(side=tk.RIGHT)
            
    def create_payload_panel(self, parent):
        frame = self.create_panel_frame(parent, "📦 PAYLOAD MANAGEMENT")
        
        # Payload weight indicator
        payload_visual = tk.Frame(frame, bg='#16213e')
        payload_visual.pack(fill=tk.X, padx=10, pady=5)
        
        self.payload_bar = ttk.Progressbar(payload_visual, length=280, mode='determinate',
                                           maximum=250, value=0)
        self.payload_bar.pack()
        
        self.payload_weight_label = tk.Label(payload_visual, text="0 / 250 KG",
                                             font=('Segoe UI', 14, 'bold'),
                                             fg='#00d4ff', bg='#16213e')
        self.payload_weight_label.pack()
        
        # Payload details
        payload_params = [
            ('Payload Status', 'status'),
            ('Secured', 'secured'),
            ('Cargo Temp', 'cargo_temp'),
            ('Center of Gravity', 'cog'),
        ]
        
        self.payload_labels = {}
        for name, key in payload_params:
            row = tk.Frame(frame, bg='#16213e')
            row.pack(fill=tk.X, padx=10, pady=2)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e', width=15, anchor='w').pack(side=tk.LEFT)
            
            self.payload_labels[key] = tk.Label(row, text="--",
                                                font=('Consolas', 10),
                                                fg='#ffd700', bg='#16213e')
            self.payload_labels[key].pack(side=tk.RIGHT)
            
    def create_safety_panel(self, parent):
        frame = self.create_panel_frame(parent, "🛡️ OBSTACLE DETECTION")
        
        # Obstacle distances
        obstacle_frame = tk.Frame(frame, bg='#16213e')
        obstacle_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.obstacle_labels = {}
        directions = [
            ('Front', 'front'), ('Back', 'back'),
            ('Left', 'left'), ('Right', 'right'),
            ('Above', 'above'), ('Below', 'below')
        ]
        
        for i, (name, key) in enumerate(directions):
            row = tk.Frame(obstacle_frame, bg='#16213e')
            row.pack(fill=tk.X, pady=1)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e', width=8, anchor='w').pack(side=tk.LEFT)
            
            self.obstacle_labels[key] = tk.Label(row, text="100m",
                                                 font=('Consolas', 10, 'bold'),
                                                 fg='#00ff88', bg='#16213e')
            self.obstacle_labels[key].pack(side=tk.RIGHT)
            
        # Airspace status
        self.airspace_label = tk.Label(frame, text="✅ Airspace Clear",
                                       font=('Segoe UI', 10, 'bold'),
                                       fg='#00ff88', bg='#16213e')
        self.airspace_label.pack(pady=5)
        
    def create_environmental_panel(self, parent):
        frame = self.create_panel_frame(parent, "🌤️ ENVIRONMENTAL")
        
        env_params = [
            ('Wind Speed', 'wind_speed', 'km/h'),
            ('Wind Direction', 'wind_dir', '°'),
            ('Temperature', 'env_temp', '°C'),
            ('Humidity', 'humidity', '%'),
            ('Pressure', 'pressure', 'hPa'),
            ('Visibility', 'visibility', 'km'),
        ]
        
        self.env_labels = {}
        for name, key, unit in env_params:
            row = tk.Frame(frame, bg='#16213e')
            row.pack(fill=tk.X, padx=10, pady=2)
            
            tk.Label(row, text=name, font=('Segoe UI', 9), fg='#aaaaaa',
                    bg='#16213e', width=15, anchor='w').pack(side=tk.LEFT)
            
            self.env_labels[key] = tk.Label(row, text=f"-- {unit}",
                                            font=('Consolas', 10),
                                            fg='#00d4ff', bg='#16213e')
            self.env_labels[key].pack(side=tk.RIGHT)
            
    # Control functions
    def arm_drone(self):
        self.drone_data['flight_mode'] = 'ARMED'
        self.flight_mode_label.config(text="MODE: ARMED", fg='#ff6b6b')
        messagebox.showinfo("Drone Status", "Drone Armed Successfully!")
        
    def disarm_drone(self):
        if self.is_flying:
            messagebox.showwarning("Warning", "Cannot disarm while flying!")
            return
        self.drone_data['flight_mode'] = 'DISARMED'
        self.flight_mode_label.config(text="MODE: DISARMED", fg='#aaaaaa')
        
    def takeoff(self):
        if self.drone_data['flight_mode'] != 'ARMED':
            messagebox.showwarning("Warning", "Please arm the drone first!")
            return
        self.is_flying = True
        self.drone_data['flight_mode'] = 'TAKEOFF'
        self.flight_mode_label.config(text="MODE: TAKEOFF", fg='#ffd700')
        
    def land(self):
        self.drone_data['flight_mode'] = 'LANDING'
        self.flight_mode_label.config(text="MODE: LANDING", fg='#00d4ff')
        
    def return_home(self):
        self.drone_data['flight_mode'] = 'RTH'
        self.drone_data['mission_status'] = 'Returning Home'
        self.flight_mode_label.config(text="MODE: RTH", fg='#ff9500')
        
    def hold_position(self):
        self.drone_data['flight_mode'] = 'POSITION HOLD'
        self.flight_mode_label.config(text="MODE: HOLD", fg='#9b59b6')
        
    def emergency_stop(self):
        response = messagebox.askyesno("EMERGENCY STOP",
                                       "Are you sure you want to trigger EMERGENCY STOP?\n"
                                       "This will immediately cut all motors!")
        if response:
            self.drone_data['flight_mode'] = 'EMERGENCY'
            self.flight_mode_label.config(text="⚠️ EMERGENCY ⚠️", fg='#ff0000')
            self.is_flying = False
            
    def draw_attitude(self):
        self.attitude_canvas.delete("all")
        
        # Draw horizon
        cx, cy = 150, 75
        radius = 60
        
        pitch = self.drone_data['pitch']
        roll = self.drone_data['roll']
        
        # Sky and ground
        self.attitude_canvas.create_arc(cx-radius, cy-radius, cx+radius, cy+radius,
                                        start=0, extent=180, fill='#4a90d9', outline='')
        self.attitude_canvas.create_arc(cx-radius, cy-radius, cx+radius, cy+radius,
                                        start=180, extent=180, fill='#8b4513', outline='')
        
        # Horizon line (affected by roll)
        roll_rad = math.radians(roll)
        x1 = cx - radius * math.cos(roll_rad)
        y1 = cy - radius * math.sin(roll_rad)
        x2 = cx + radius * math.cos(roll_rad)
        y2 = cy + radius * math.sin(roll_rad)
        self.attitude_canvas.create_line(x1, y1, x2, y2, fill='white', width=2)
        
        # Aircraft symbol
        self.attitude_canvas.create_line(cx-30, cy, cx-10, cy, fill='#ffd700', width=3)
        self.attitude_canvas.create_line(cx+10, cy, cx+30, cy, fill='#ffd700', width=3)
        self.attitude_canvas.create_oval(cx-5, cy-5, cx+5, cy+5, fill='#ffd700', outline='')
        
        # Heading indicator
        heading = self.drone_data['heading']
        self.attitude_canvas.create_text(cx, 140, text=f"HDG: {heading:.0f}°",
                                         fill='white', font=('Consolas', 10))
        
    def update_dashboard(self):
        # Simulate data updates (in real implementation, this would come from telemetry)
        if self.is_flying:
            self.simulate_flight_data()
            
        # Update time
        self.time_label.config(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        
        # Update flight parameters
        self.flight_labels['altitude'].config(text=f"{self.drone_data['altitude']:.1f} m")
        self.flight_labels['ground_speed'].config(text=f"{self.drone_data['ground_speed']:.1f} km/h")
        self.flight_labels['vertical_speed'].config(text=f"{self.drone_data['vertical_speed']:.1f} m/s")
        self.flight_labels['heading'].config(text=f"{self.drone_data['heading']:.0f}°")
        
        # Update GPS
        self.gps_label.config(text=f"{self.drone_data['gps_satellites']} SAT | {self.drone_data['gps_accuracy']:.1f}m")
        self.coord_label.config(text=f"LAT: {self.drone_data['latitude']:.4f}° | LON: {self.drone_data['longitude']:.4f}°")
        
        # Update attitude
        self.attitude_labels['pitch'].config(text=f"{self.drone_data['pitch']:.1f}°")
        self.attitude_labels['roll'].config(text=f"{self.drone_data['roll']:.1f}°")
        self.attitude_labels['yaw'].config(text=f"{self.drone_data['yaw']:.1f}°")
        self.draw_attitude()
        
        # Update navigation
        self.nav_labels['mission_status'].config(text=self.drone_data['mission_status'])
        self.nav_labels['waypoints'].config(text=f"{self.drone_data['waypoints_completed']}/{self.drone_data['waypoints_total']}")
        self.nav_labels['distance'].config(text=f"{self.drone_data['distance_to_dest']:.1f} km")
        self.nav_labels['eta'].config(text=self.drone_data['eta'])
        self.nav_labels['home'].config(text=f"{self.drone_data['home_distance']:.1f} km")
        self.nav_labels['geofence'].config(text=self.drone_data['geofence_status'])
        
        # Update battery
        battery_pct = self.drone_data['battery_percentage']
        self.battery_bar['value'] = battery_pct
        self.battery_percent_label.config(text=f"{battery_pct:.0f}%")
        
        if battery_pct > 50:
            self.battery_percent_label.config(fg='#00ff88')
        elif battery_pct > 20:
            self.battery_percent_label.config(fg='#ffd700')
        else:
            self.battery_percent_label.config(fg='#ff0000')
            
        self.battery_labels['voltage'].config(text=f"{self.drone_data['battery_voltage']:.1f} V")
        self.battery_labels['current'].config(text=f"{self.drone_data['battery_current']:.1f} A")
        self.battery_labels['bat_temp'].config(text=f"{self.drone_data['battery_temp']:.1f} °C")
        self.battery_labels['power'].config(text=f"{self.drone_data['power_consumption']:.0f} W")
        self.battery_labels['flight_time'].config(text=f"{self.drone_data['estimated_flight_time']} min")
        
        # Update payload
        payload = self.drone_data['payload_weight']
        self.payload_bar['value'] = payload
        self.payload_weight_label.config(text=f"{payload:.1f} / 250 KG")
        
        payload_pct = (payload / 250) * 100
        if payload_pct > 90:
            self.payload_weight_label.config(fg='#ff0000')
        elif payload_pct > 70:
            self.payload_weight_label.config(fg='#ffd700')
        else:
            self.payload_weight_label.config(fg='#00d4ff')
            
        self.payload_labels['status'].config(text="Loaded" if payload > 0 else "Empty")
        self.payload_labels['secured'].config(text="✅ Yes" if self.drone_data['payload_secured'] else "❌ No")
        self.payload_labels['cargo_temp'].config(text=f"{self.drone_data['payload_temp']:.1f} °C")
        self.payload_labels['cog'].config(text=self.drone_data['center_of_gravity'])
        
        # Update motors
        for i in range(8):
            rpm = self.drone_data['motor_rpm'][i]
            temp = self.drone_data['motor_temp'][i]
            health = self.drone_data['motor_health'][i]
            
            self.motor_bars[i]['value'] = (rpm / 10000) * 100  # Assuming max 10000 RPM
            self.motor_labels[i].config(text=f"{temp}°C\n{health}%")
            
            if health < 80:
                self.motor_labels[i].config(fg='#ff0000')
            elif temp > 60:
                self.motor_labels[i].config(fg='#ffd700')
            else:
                self.motor_labels[i].config(fg='#00ff88')
                
        # Update obstacles
        for direction in ['front', 'back', 'left', 'right', 'above', 'below']:
            dist = self.drone_data[f'obstacle_{direction}']
            self.obstacle_labels[direction].config(text=f"{dist:.0f}m")
            
            if dist < 5:
                self.obstacle_labels[direction].config(fg='#ff0000')
            elif dist < 15:
                self.obstacle_labels[direction].config(fg='#ffd700')
            else:
                self.obstacle_labels[direction].config(fg='#00ff88')
                
        # Update environmental
        self.env_labels['wind_speed'].config(text=f"{self.drone_data['wind_speed']:.1f} km/h")
        self.env_labels['wind_dir'].config(text=f"{self.drone_data['wind_direction']}°")
        self.env_labels['env_temp'].config(text=f"{self.drone_data['air_temp']:.1f} °C")
        self.env_labels['humidity'].config(text=f"{self.drone_data['humidity']:.0f}%")
        self.env_labels['pressure'].config(text=f"{self.drone_data['air_pressure']:.1f} hPa")
        self.env_labels['visibility'].config(text=f"{self.drone_data['visibility']:.1f} km")
        
        # Update communication
        signal = self.drone_data['signal_strength']
        latency = self.drone_data['latency']
        self.signal_label.config(text=f"📶 Signal: {signal}% | Latency: {latency}ms")
        
        # Schedule next update
        self.root.after(100, self.update_dashboard)
        
    def simulate_flight_data(self):
        """Simulate realistic flight data for demonstration"""
        # Altitude stabilization
        if self.drone_data['flight_mode'] == 'TAKEOFF':
            if self.drone_data['altitude'] < 50:
                self.drone_data['altitude'] += random.uniform(1, 3)
                self.drone_data['vertical_speed'] = random.uniform(2, 4)
            else:
                self.drone_data['flight_mode'] = 'AUTO'
                self.flight_mode_label.config(text="MODE: AUTO", fg='#00ff88')
                
        elif self.drone_data['flight_mode'] == 'LANDING':
            if self.drone_data['altitude'] > 0.5:
                self.drone_data['altitude'] -= random.uniform(0.5, 1.5)
                self.drone_data['vertical_speed'] = random.uniform(-2, -1)
            else:
                self.drone_data['altitude'] = 0
                self.is_flying = False
                self.drone_data['flight_mode'] = 'LANDED'
                self.flight_mode_label.config(text="MODE: LANDED", fg='#00d4ff')
                
        # Simulate movement
        if self.is_flying:
            self.drone_data['ground_speed'] = random.uniform(30, 50)
            self.drone_data['heading'] = (self.drone_data['heading'] + random.uniform(-1, 1)) % 360
            self.drone_data['pitch'] = random.uniform(-5, 5)
            self.drone_data['roll'] = random.uniform(-10, 10)
            self.drone_data['yaw'] = self.drone_data['heading']
            
            # Battery drain
            self.drone_data['battery_percentage'] = max(0, self.drone_data['battery_percentage'] - 0.02)
            self.drone_data['battery_voltage'] = 44 + (self.drone_data['battery_percentage'] / 100) * 8
            self.drone_data['battery_current'] = random.uniform(80, 150)
            self.drone_data['power_consumption'] = self.drone_data['battery_voltage'] * self.drone_data['battery_current']
            self.drone_data['battery_temp'] = random.uniform(35, 45)
            
            # Motor simulation
            base_rpm = 4000 + (self.drone_data['payload_weight'] / 250) * 3000
            for i in range(8):
                self.drone_data['motor_rpm'][i] = base_rpm + random.uniform(-200, 200)
                self.drone_data['motor_temp'][i] = random.randint(40, 55)
                
            # Environmental changes
            self.drone_data['wind_speed'] = random.uniform(5, 25)
            self.drone_data['wind_direction'] = random.randint(0, 360)


def main():
    root = tk.Tk()
    
    # Style configuration
    style = ttk.Style()
    style.theme_use('clam')
    style.configure("TProgressbar", thickness=20, troughcolor='#0a0a1a',
                    background='#00ff88', bordercolor='#16213e')
    
    app = DroneDashboard(root)
    root.mainloop()


if __name__ == "__main__":
    main()
