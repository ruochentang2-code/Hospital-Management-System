import tkinter as tk
from tkinter import messagebox
from doctor_info import show_doctor_info, generate_doctors
from personal_center import show_personal_center
from doctor_recommendation import RecommendationGUI


class HospitalManagementSystem:
    def __init__(self):
        self.root = tk.Tk()
        # load docter infomation
        from doctor_info import get_doctors_data
        self.doctors_data = get_doctors_data()
        self.setup_main_window()
        self.create_widgets()


    def setup_main_window(self):
        """set up main window"""
        self.root.title('Hospital Management System')
        self.root.geometry('900x700')
        self.root.configure(bg='#F8FBFF')
        self.root.resizable(False, False)
        self.center_window(900, 700)

    def center_window(self, width, height):
        """center the window"""
        self.root.update_idletasks()
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x = (screen_width - width) // 2
        y = (screen_height - height) // 2
        self.root.geometry(f"{width}x{height}+{x}+{y}")

    def create_widgets(self):
        """mian interface components"""
        header_frame = tk.Frame(self.root, bg='#4A90E2', height=180)
        header_frame.pack(fill='x', pady=(0, 30))
        header_frame.pack_propagate(False)

        #set welcome label
        welcome_label = tk.Label(header_frame, text='🏥 Hospital Management System',
                                 font=('Arial', 28, 'bold'), bg='#4A90E2', fg='white',
                                 pady=30)
        welcome_label.pack(expand=True)

        subtitle_label = tk.Label(header_frame, text='Comprehensive Healthcare Solution',
                                  font=('Arial', 16), bg='#4A90E2', fg='#E3F2FD',
                                  pady=10)
        subtitle_label.pack()

        # main content
        content_frame = tk.Frame(self.root, bg='#F8FBFF')
        content_frame.pack(fill='both', expand=True, padx=60, pady=20)

        # function buttons
        buttons_info = [
            ('👨‍⚕️ Doctor Information', show_doctor_info, '#4A90E2'),
            ('👤 Personal Center', show_personal_center, '#6C63FF'),
            ('📅 Make Appointment', self.show_appointment_system, '#36B37E'),
            ('🎯 Intelligent Recommendation', self.show_recommendation_system, '#FF6B6B')
        ]

        for text, command, color in buttons_info:
            btn_frame = tk.Frame(content_frame, bg='#F8FBFF')
            btn_frame.pack(pady=15)

            btn = tk.Button(btn_frame, text=text, font=('Arial', 16, 'bold'),
                            fg='white', command=command, pady=18,
                            bg=color, width=25, bd=0, cursor='hand2',
                            activebackground=self.darken_color(color),
                            activeforeground='white',
                            relief='flat')
            btn.pack()
            # hover effect
            self.create_hover_effect(btn, color)

    def create_hover_effect(self, button, color):
        """create hover effect"""

        def on_enter(e):
            button['bg'] = self.darken_color(color)

        def on_leave(e):
            button['bg'] = color

        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def darken_color(self, color):
        """create hover effect color"""
        color_map = {
            '#4A90E2': '#357ABD',
            '#6C63FF': '#554FD8',
            '#36B37E': '#2A8C63',
            '#FF6B6B': '#E05555'
        }
        return color_map.get(color, color)

    def get_patient_name(self):
        """get patient names from files"""
        try:
            with open('patient_info.txt', 'r', encoding='utf-8') as f:
                return f.readline().strip()
        except:
            return "Guest Patient"

    def show_appointment_system(self):
        """Show appointment system"""
        try:
            from AppointmentApp import AppointmentApp
            AppointmentApp(self.root)
        except Exception as e:
            messagebox.showerror('Error', f'Failed to load appointment system: {str(e)}')

    def show_recommendation_system(self):
        """Show intelligent recommendation system"""
        try:
            RecommendationGUI(self.root, self.doctors_data)
        except Exception as e:
            messagebox.showerror('Error', f'Failed to load recommendation system: {str(e)}')

    def run(self):
        """execute main loop"""
        self.root.mainloop()

if __name__ == '__main__':
    app = HospitalManagementSystem()
    app.run()