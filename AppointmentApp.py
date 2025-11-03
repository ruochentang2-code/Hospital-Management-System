import tkinter as tk
from tkinter import messagebox, ttk
from doctor_info import generate_doctors
import os
from datetime import datetime


class AppointmentQueue:
    """
    appointment queue system
    catergorize by doctor, quene by condition severity and time
    """
    def __init__(self):
        # quene data storage file
        self.queue_file = 'appointment_queue.txt'

    def add_to_queue(self, doctor_name, time_slot, patient_id, patient_name, urgency_level):
        """
        add patient to queue
        """
        try:
            # read exsiting quene data
            queues = {}
            if os.path.exists(self.queue_file):
                with open(self.queue_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        parts = line.strip().split(',')
                        if len(parts) >= 6:
                            # use docter + time slot as key
                            key = f"{parts[0]}_{parts[1]}"
                            if key not in queues:
                                queues[key] = []
                            queues[key].append({
                                'patient_id': parts[2],
                                'patient_name': parts[3],
                                'urgency_level': parts[4],
                                'timestamp': parts[5]
                            })
            # generate current patient's quene key
            key = f"{doctor_name}_{time_slot}"
            if key not in queues:
                queues[key] = []
            # get current timestamp
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            # create new patient record
            new_patient = {
                'patient_id': patient_id,
                'patient_name': patient_name,
                'urgency_level': urgency_level,
                'timestamp': current_time
            }

            # Condition severity weights
            urgency_weights = {
                'critical': 4,
                'severe': 3,
                'moderate': 2,
                'mild': 1
            }

            # Calculate new patient's weight
            new_patient_weight = urgency_weights.get(urgency_level, 0)

            # Find appropriate insertion position
            insert_index = 0
            for i, patient in enumerate(queues[key]):
                patient_weight = urgency_weights.get(patient['urgency_level'], 0)

                # More severe conditions go first
                if new_patient_weight > patient_weight:
                    insert_index = i
                    break
                # Same severity level, sort by time (earlier first)
                elif new_patient_weight == patient_weight:
                    if current_time < patient['timestamp']:
                        insert_index = i
                        break
                # If current patient has more severe condition or earlier time, new patient goes after
                insert_index = i + 1

            queues[key].insert(insert_index, new_patient)

            # Write updated queue back to file
            with open(self.queue_file, 'w', encoding='utf-8') as f:
                for queue_key, patients in queues.items():
                    doctor, time = queue_key.split('_')
                    for patient in patients:
                        f.write(
                            f"{doctor},{time},{patient['patient_id']},{patient['patient_name']},{patient['urgency_level']},{patient['timestamp']}\n")

            # Return patient's position in queue
            return insert_index + 1

        except Exception as e:
            # show error message
            messagebox.showerror('Error', f'Failed to add to queue: {str(e)}')
            return 1

    def get_queue_info(self, doctor_name, time_slot):
        """
        Get queue information for specific doctor and time slot
        """
        try:
            if not os.path.exists(self.queue_file):
                return []

            queue_info = []
            with open(self.queue_file, 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split(',')
                    # Check if matches specified doctor and time slot
                    if len(parts) >= 6 and parts[0] == doctor_name and parts[1] == time_slot:
                        queue_info.append({
                            'patient_name': parts[3],
                            'urgency_level': parts[4],
                            'timestamp': parts[5]
                        })
            return queue_info
        except Exception:
            return []


def center_window(window, width, height):
    """
     Center window on screen
    """
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")


def create_hover_effect(button, normal_color, hover_color):
    """
    Create button hover effect
    """

    def on_enter(e):
        button['bg'] = hover_color

    def on_leave(e):
        button['bg'] = normal_color

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


class AppointmentApp:
    """
    Provide user-friendly appointment interface, handle appointment requests
    """

    def __init__(self, parent):
        # Parent window
        self.parent = parent
        # Patient ID
        self.patient_id = "default_patient"
        # Initialize queue system
        self.queue_system = AppointmentQueue()
        from doctor_info import get_doctors_data
        self.doctors_data = get_doctors_data()
        # Create appointment window
        self.create_appointment_window()

    def create_appointment_window(self):
        """Create appointment window interface"""
        self.window = tk.Toplevel(self.parent)
        self.window.title('Make Appointment')
        self.window.configure(bg='#F8FBFF')
        self.window.geometry('900x750')
        self.window.resizable(False, False)
        center_window(self.window, 900, 750)

        # Create title area
        header_frame = tk.Frame(self.window, bg='#36B37E', height=80)
        header_frame.pack(fill='x', pady=(0, 15))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame, text='📅 Make an Appointment',
                               font=('Arial', 20, 'bold'), bg='#36B37E', fg='white', pady=20)
        title_label.pack(expand=True)

        # Create input area frame
        input_frame = tk.Frame(self.window, bg='#F8FBFF')
        input_frame.pack(fill='both', expand=True, padx=50, pady=15)

        # Symptom description area
        symptom_frame = tk.Frame(input_frame, bg='#F8FBFF')
        symptom_frame.pack(fill='x', pady=10)

        tk.Label(symptom_frame, text='Symptoms Description:', font=('Arial', 12, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 5))

        # Symptom description text box
        self.symptom_text = tk.Text(symptom_frame, font=('Arial', 11),
                                    height=3, width=60, relief='solid', bd=1)
        self.symptom_text.pack(fill='x', pady=5)

        # Condition severity selection area
        urgency_frame = tk.Frame(input_frame, bg='#F8FBFF')
        urgency_frame.pack(fill='x', pady=10)

        tk.Label(urgency_frame, text='Condition Severity:', font=('Arial', 12, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 5))

        # Condition severity radio buttons
        self.urgency_var = tk.StringVar(value='moderate')

        urgency_options = [
            ('😊 Mild (minor discomfort)', 'mild'),
            ('😐 Moderate (affecting daily activities)', 'moderate'),
            ('😫 Severe (significant impact)', 'severe'),
            ('🚨 Critical (emergency situation)', 'critical')
        ]

        for text, value in urgency_options:
            tk.Radiobutton(urgency_frame, text=text, variable=self.urgency_var,
                           value=value, font=('Arial', 10), bg='#F8FBFF', fg='#333333',
                           selectcolor='#36B37E').pack(anchor='w', pady=1)
        # Doctor selection area
        doctor_frame = tk.Frame(input_frame, bg='#F8FBFF')
        doctor_frame.pack(fill='x', pady=10)

        tk.Label(doctor_frame, text='Select Doctor:', font=('Arial', 12, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 5))

        self.doctor_var = tk.StringVar()
        self.doctor_combo = ttk.Combobox(doctor_frame, textvariable=self.doctor_var,
                                         font=('Arial', 11), state='readonly')

        # Get all doctor data and generate options
        doctor_names = [f"Dr. {doctor['name']} - {doctor['department']}" for doctor in self.doctors_data]

        self.doctor_combo['values'] = doctor_names
        if doctor_names:
            self.doctor_combo.set(doctor_names[0])
        self.doctor_combo.pack(fill='x', pady=5)

        # Bind doctor selection event
        self.doctor_combo.bind('<<ComboboxSelected>>', self.on_doctor_selected)

        # Time slot selection area
        time_frame = tk.Frame(input_frame, bg='#F8FBFF')
        time_frame.pack(fill='x', pady=10)

        tk.Label(time_frame, text='Preferred Time:', font=('Arial', 12, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 5))

        self.time_var = tk.StringVar()
        self.time_combo = ttk.Combobox(time_frame, textvariable=self.time_var,
                                       font=('Arial', 11), state='readonly')

        # Initialize as empty, wait for doctor selection
        self.time_combo['values'] = []
        self.time_combo.set('Please select a doctor first')
        self.time_combo.pack(fill='x', pady=5)

        # Submit button area
        button_frame = tk.Frame(self.window, bg='#F8FBFF')
        button_frame.pack(fill='x', pady=20)

        submit_btn = tk.Button(button_frame, text='Submit Appointment 📋',
                               font=('Arial', 14, 'bold'), bg='#36B37E', fg='white',
                               command=self.submit_appointment, pady=10, width=20,
                               cursor='hand2', bd=0)
        submit_btn.pack(pady=10)
        create_hover_effect(submit_btn, '#36B37E', '#2A8C63')
        # Initial update of time slots
        self.update_time_slots()

    def on_doctor_selected(self, event):
        """Update available time slots when doctor selection changes"""
        self.update_time_slots()

    def update_time_slots(self):
        """Update available time slots based on selected doctor"""
        selected_doctor_text = self.doctor_var.get()

        if not selected_doctor_text or selected_doctor_text == 'Please select a doctor first':
            self.time_combo['values'] = []
            self.time_combo.set('Please select a doctor first')
            return

        # Find selected doctor
        selected_doctor = None
        for doctor in self.doctors_data:
            doctor_text = f"Dr. {doctor['name']} - {doctor['department']}"
            if doctor_text == selected_doctor_text:
                selected_doctor = doctor
                break

        if not selected_doctor:
            self.time_combo['values'] = []
            self.time_combo.set('Doctor not found')
            return

        # Get doctor's schedule and generate available time slots
        available_slots = self.get_available_time_slots(selected_doctor['schedule'])

        if available_slots:
            self.time_combo['values'] = available_slots
            self.time_combo.set(available_slots[0])
        else:
            self.time_combo['values'] = []
            self.time_combo.set('No available time slots')

    def get_available_time_slots(self, schedule):
        """Generate available time slots based on doctor's schedule"""
        available_slots = []

        # Define time slot mapping
        time_slot_mapping = {
            'Monday Morning': 'Monday Morning 8:00-12:00',
            'Monday Afternoon': 'Monday Afternoon 14:00-18:00',
            'Tuesday Morning': 'Tuesday Morning 8:00-12:00',
            'Tuesday Afternoon': 'Tuesday Afternoon 14:00-18:00',
            'Wednesday Morning': 'Wednesday Morning 8:00-12:00',
            'Wednesday Afternoon': 'Wednesday Afternoon 14:00-18:00',
            'Thursday Morning': 'Thursday Morning 8:00-12:00',
            'Thursday Afternoon': 'Thursday Afternoon 14:00-18:00',
            'Friday Morning': 'Friday Morning 8:00-12:00',
            'Friday Afternoon': 'Friday Afternoon 14:00-18:00',
            'Saturday Morning': 'Saturday Morning 8:00-12:00',
            'Saturday Afternoon': 'Saturday Afternoon 14:00-18:00',
            'Sunday Morning': 'Sunday Morning 8:00-12:00',
            'Sunday Afternoon': 'Sunday Afternoon 14:00-18:00'
        }

        # Check each day's schedule
        for day, shift_info in schedule.items():
            if shift_info != 'rest':
                if 'Morning' in shift_info:
                    morning_slot = f"{day} Morning"
                    if morning_slot in time_slot_mapping:
                        available_slots.append(time_slot_mapping[morning_slot])
                if 'Afternoon' in shift_info:
                    afternoon_slot = f"{day} Afternoon"
                    if afternoon_slot in time_slot_mapping:
                        available_slots.append(time_slot_mapping[afternoon_slot])

        return available_slots

    def submit_appointment(self):
        """
        Handle appointment submission
        Validate input, add to queue, save appointment information
        """
        # Get user input
        symptoms = self.symptom_text.get('1.0', tk.END).strip()
        doctor = self.doctor_var.get()
        time_slot = self.time_var.get()
        urgency_level = self.urgency_var.get()

        if not symptoms:
            messagebox.showwarning('Input Error', 'Please describe your symptoms.')
            return

        if not doctor or doctor == 'Please select a doctor first':
            messagebox.showwarning('Input Error', 'Please select a doctor.')
            return

        if not time_slot or time_slot == 'Please select a doctor first' or time_slot == 'No available time slots':
            messagebox.showwarning('Input Error', 'Please select a time slot.')
            return

        # Get patient information
        patient_name = "Unknown"
        try:
            if os.path.exists('patient_info.txt'):
                with open('patient_info.txt', 'r', encoding='utf-8') as f:
                    patient_name = f.readline().strip() or "Unknown"
        except:
            pass

        # Add to appointment queue
        queue_position = self.queue_system.add_to_queue(
            doctor, time_slot, self.patient_id, patient_name, urgency_level
        )

        # Save appointment information to file
        try:
            with open('appointments.txt', 'a', encoding='utf-8') as file:
                file.write(f'Patient: {patient_name}\n')
                file.write(f'Doctor: {doctor}\n')
                file.write(f'Time: {time_slot}\n')
                file.write(f'Urgency: {urgency_level}\n')
                file.write(f'Symptoms: {symptoms}\n')
                file.write(f'Queue Position: {queue_position}\n')
                file.write(f'Appointment Time: {datetime.now().strftime("%Y-%m-%d %H:%M")}\n')
                file.write('-' * 50 + '\n')

            # Get current queue information
            queue_info = self.queue_system.get_queue_info(doctor, time_slot)

            # Build success message
            success_msg = f'✅ Appointment submitted successfully!\n\n'
            success_msg += f'Doctor: {doctor}\n'
            success_msg += f'Time: {time_slot}\n'
            success_msg += f'Urgency: {urgency_level}\n'
            success_msg += f'Queue Position: {queue_position}\n\n'

            # Add queue rules explanation
            success_msg += '📋 Queue Rules:\n'
            success_msg += '- Patients are grouped by doctor and time slot\n'
            success_msg += '- Critical patients are seen first\n'
            success_msg += '- Same urgency level: earlier appointments first\n\n'

            # Show current queue situation
            if queue_info:
                success_msg += 'Current queue for this time slot:\n'
                for i, patient in enumerate(queue_info[:5]):
                    # Select emoji based on condition severity
                    urgency_emoji = {
                        'critical': '🚨',
                        'severe': '😫',
                        'moderate': '😐',
                        'mild': '😊'
                    }.get(patient['urgency_level'], '❓')

                    success_msg += f"{i + 1}. {patient['patient_name']} {urgency_emoji}\n"

                # If queue is too long, show remaining count
                if len(queue_info) > 5:
                    success_msg += f'... and {len(queue_info) - 5} more patients\n'

            # Show success message
            messagebox.showinfo('Appointment Success', success_msg)

            # Clear symptom input box
            self.symptom_text.delete('1.0', tk.END)

        except Exception as e:
            # Error handling
            messagebox.showerror('Error', f'Failed to save appointment: {str(e)}')


def show_appointment():
    """
    Entry function to show appointment window
    Ensure window is created in correct Tk instance
    """
    root = tk._default_root
    if root:
        app = AppointmentApp(root)
    else:
        root = tk.Tk()
        root.withdraw()
        app = AppointmentApp(root)