import tkinter as tk
from tkinter import messagebox
import os


def center_window(window, width, height):
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")


def darken_color(color):
    """Darken color for hover effect"""
    color_map = {
        '#36B37E': '#2A8C63',
        '#4A90E2': '#357ABD',
        '#FF6B6B': '#E05555',
        '#6C63FF': '#554FD8'
    }
    return color_map.get(color, color)


def show_personal_center():
    """Show personal center page"""

    patient_name = tk.StringVar()
    patient_age = tk.StringVar()
    patient_gender = tk.StringVar()
    patient_allergy = tk.StringVar()

    window = tk.Toplevel()
    window.title('Personal Center')
    window.configure(bg='#F8FBFF')
    window.geometry('1000x700')
    center_window(window, 1000, 700)

    main_container = tk.Frame(window, bg='#F8FBFF')
    main_container.pack(fill='both', expand=True)

    canvas = tk.Canvas(main_container, bg='#F8FBFF', highlightthickness=0)
    scrollbar = tk.Scrollbar(main_container, orient='vertical', command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg='#F8FBFF')

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    # Title area
    header_frame = tk.Frame(scrollable_frame, bg='#6C63FF', height=100)
    header_frame.pack(fill='x', pady=(0, 20))
    header_frame.pack_propagate(False)

    title_label = tk.Label(header_frame, text='👤 Personal Center',
                           font=('Arial', 24, 'bold'), bg='#6C63FF', fg='white', pady=30)
    title_label.pack(expand=True)

    # Main content area - use grid layout
    main_frame = tk.Frame(scrollable_frame, bg='#F8FBFF')
    main_frame.pack(fill='both', expand=True, padx=40, pady=20)

    # Use grid layout
    left_frame = tk.Frame(main_frame, bg='#F8FBFF', width=500)
    left_frame.grid(row=0, column=0, sticky='nsew', padx=(0, 20))

    right_frame = tk.Frame(main_frame, bg='#F8FBFF', width=400)
    right_frame.grid(row=0, column=1, sticky='nsew', padx=(20, 0))

    main_frame.grid_columnconfigure(0, weight=3)
    main_frame.grid_columnconfigure(1, weight=2)
    main_frame.grid_rowconfigure(0, weight=1)

    # Personal information form
    form_card = tk.Frame(left_frame, bg='white', relief='raised', bd=1)
    form_card.pack(fill='both', expand=True, pady=(0, 10))

    tk.Label(form_card, text='📝 Personal Information Form',
             font=('Arial', 16, 'bold'), bg='white', fg='#333333').pack(pady=15)

    def create_form_field(parent, label, variable, row):
        """Create form field"""
        field_frame = tk.Frame(parent, bg='white')
        field_frame.pack(fill='x', padx=25, pady=8)

        tk.Label(field_frame, text=label, font=('Arial', 11, 'bold'),
                 bg='white', fg='#666666').pack(anchor='w')

        if label == 'Drug Allergy History:':
            entry = tk.Text(field_frame, font=('Arial', 10), height=3,
                            relief='solid', bd=1)
            entry.pack(fill='x', pady=3)

            def update_var(event=None):
                variable.set(entry.get('1.0', tk.END).strip())

            entry.bind('<KeyRelease>', update_var)

            def update_text(*args):
                entry.delete('1.0', tk.END)
                entry.insert('1.0', variable.get())

            variable.trace('w', update_text)
            return entry
        else:
            entry = tk.Entry(field_frame, textvariable=variable, font=('Arial', 11),
                             relief='solid', bd=1)
            entry.pack(fill='x', pady=3)
            return entry

    name_entry = create_form_field(form_card, 'Full Name:', patient_name, 0)
    age_entry = create_form_field(form_card, 'Age:', patient_age, 1)

    # Gender selection
    gender_frame = tk.Frame(form_card, bg='white')
    gender_frame.pack(fill='x', padx=25, pady=8)

    tk.Label(gender_frame, text='Gender:', font=('Arial', 11, 'bold'),
             bg='white', fg='#666666').pack(anchor='w')

    gender_radio_frame = tk.Frame(gender_frame, bg='white')
    gender_radio_frame.pack(fill='x', pady=3)

    gender_var = tk.StringVar()

    male_radio = tk.Radiobutton(gender_radio_frame, text='Male', variable=gender_var,
                                value='Male', font=('Arial', 10), bg='white',
                                selectcolor='#6C63FF')
    male_radio.pack(side='left', padx=(0, 20))

    female_radio = tk.Radiobutton(gender_radio_frame, text='Female', variable=gender_var,
                                  value='Female', font=('Arial', 10), bg='white',
                                  selectcolor='#6C63FF')
    female_radio.pack(side='left')

    # Synchronize gender variable
    def update_gender_var(*args):
        gender_var.set(patient_gender.get())

    patient_gender.trace('w', update_gender_var)

    def update_patient_gender(*args):
        patient_gender.set(gender_var.get())

    gender_var.trace('w', update_patient_gender)

    allergy_entry = create_form_field(form_card, 'Drug Allergy History:', patient_allergy, 3)

    # Quick actions card
    action_card = tk.Frame(right_frame, bg='white', relief='raised', bd=1)
    action_card.pack(fill='both', expand=True)

    tk.Label(action_card, text='🚀 Quick Actions', font=('Arial', 16, 'bold'),
             bg='white', fg='#666666').pack(pady=15)

    # Create button container
    button_container = tk.Frame(action_card, bg='white')
    button_container.pack(fill='both', expand=True, padx=20, pady=10)

    def create_action_button(parent, text, command, color):
        """Create action button"""
        btn = tk.Button(parent, text=text, font=('Arial', 11, 'bold'),
                        bg=color, fg='white', command=command,
                        pady=10, width=22, cursor='hand2', bd=0)
        btn.pack(pady=6, fill='x')

        def on_enter(e):
            btn['bg'] = darken_color(color)

        def on_leave(e):
            btn['bg'] = color

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)
        return btn

    def read_patient_info():
        """Read patient information from file and update interface"""
        try:
            if os.path.exists('patient_info.txt'):
                with open('patient_info.txt', 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                    if len(lines) >= 4:
                        patient_name.set(lines[0].strip() if lines[0].strip() else '')
                        patient_age.set(lines[1].strip() if lines[1].strip() else '')
                        patient_gender.set(lines[2].strip() if lines[2].strip() else '')
                        allergy_text = lines[3].strip() if lines[3].strip() else ''
                        patient_allergy.set(allergy_text)
                        # Update allergy history text box
                        allergy_entry.delete('1.0', tk.END)
                        allergy_entry.insert('1.0', allergy_text)
                        # Set gender radio buttons
                        gender_var.set(patient_gender.get())
            else:
                # File doesn't exist, clear all fields
                patient_name.set('')
                patient_age.set('')
                patient_gender.set('')
                patient_allergy.set('')
                # Clear allergy history text box
                allergy_entry.delete('1.0', tk.END)
        except Exception as e:
            messagebox.showerror('Error', f'Failed to read patient information: {str(e)}')

    def save_patient_info():
        """Save patient information to file"""
        try:
            with open('patient_info.txt', 'w', encoding='utf-8') as f:
                f.write(patient_name.get() + '\n')
                f.write(patient_age.get() + '\n')
                f.write(patient_gender.get() + '\n')
                f.write(patient_allergy.get() + '\n')
            messagebox.showinfo('Success', '✅ Information saved successfully!')
        except Exception as e:
            messagebox.showerror('Error', f'Failed to save information: {str(e)}')

    def show_patient_info():
        """Show patient information in new window"""
        info_window = tk.Toplevel(window)
        info_window.title('Personal Information')
        info_window.configure(bg='#F8FBFF')
        info_window.geometry('500x400')
        center_window(info_window, 500, 400)

        # Information display frame
        info_frame = tk.Frame(info_window, bg='white', relief='raised', bd=1)
        info_frame.pack(fill='both', expand=True, padx=20, pady=20)

        # Build information text
        info_text = f"👤 Personal Information\n\n"
        info_text += f"📝 Name: {patient_name.get() or 'Not provided'}\n\n"
        info_text += f"🎂 Age: {patient_age.get() or 'Not provided'}\n\n"
        info_text += f"⚧️ Gender: {patient_gender.get() or 'Not provided'}\n\n"
        info_text += f"💊 Allergy History: {patient_allergy.get() or 'None'}"

        # Information label
        info_label = tk.Label(info_frame, text=info_text, font=('Arial', 14),
                              bg='white', fg='#333333', justify='left')
        info_label.pack(pady=20)

        # Close button
        close_btn = tk.Button(info_frame, text='Close', font=('Arial', 12),
                              bg='#6C63FF', fg='white', command=info_window.destroy,
                              padx=20, pady=8)
        close_btn.pack(pady=10)

    def view_appointment_history():
        """View appointment history"""
        try:
            if not os.path.exists('appointments.txt'):
                messagebox.showinfo('No Appointments', 'You have no appointment history.')
                return

            # Create history record window
            history_window = tk.Toplevel(window)
            history_window.title('Appointment History')
            history_window.configure(bg='#F8FBFF')
            history_window.geometry('800x600')
            center_window(history_window, 800, 600)

            # Title
            title_frame = tk.Frame(history_window, bg='#F8FBFF')
            title_frame.pack(fill='x', padx=20, pady=10)

            tk.Label(title_frame, text='📋 Appointment History',
                     font=('Arial', 18, 'bold'), bg='#F8FBFF', fg='#333333').pack()

            # Text display frame
            text_frame = tk.Frame(history_window, bg='#FFFFFF', relief='solid', bd=1)
            text_frame.pack(fill='both', expand=True, padx=20, pady=10)

            text_widget = tk.Text(text_frame, font=('Arial', 11), wrap=tk.WORD, padx=15, pady=15)
            scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)

            # Read and display appointment history
            with open('appointments.txt', 'r', encoding='utf-8') as f:
                content = f.read()
                if not content.strip():
                    text_widget.insert('1.0', 'No appointment history found.')
                else:
                    formatted_content = content
                    text_widget.insert('1.0', formatted_content)

            # Set to read-only
            text_widget.config(state=tk.DISABLED)

            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

            # Bind mouse wheel event
            def _on_mousewheel(event):
                text_widget.yview_scroll(int(-1 * (event.delta / 120)), "units")

            text_widget.bind("<MouseWheel>", _on_mousewheel)

            # For Linux systems
            text_widget.bind("<Button-4>", lambda e: text_widget.yview_scroll(-1, "units"))
            text_widget.bind("<Button-5>", lambda e: text_widget.yview_scroll(1, "units"))

            button_frame = tk.Frame(history_window, bg='#F8FBFF')
            button_frame.pack(fill='x', padx=20, pady=10)

            # Close button
            close_btn = tk.Button(button_frame, text='Close', font=('Arial', 12),
                                  bg='#6C63FF', fg='white', command=history_window.destroy,
                                  padx=20, pady=8, cursor='hand2', bd=0)
            close_btn.pack(side=tk.RIGHT, padx=5)

            # Add hover effect
            def create_button_hover(btn, normal_color, hover_color):
                def on_enter(e):
                    btn['bg'] = hover_color

                def on_leave(e):
                    btn['bg'] = normal_color

                btn.bind("<Enter>", on_enter)
                btn.bind("<Leave>", on_leave)

            create_button_hover(close_btn, '#6C63FF', '#554FD8')

        except Exception as e:
            messagebox.showerror('Error', f'Failed to read appointment history: {str(e)}')

    def view_queue_position():
        """View current queue position"""
        try:
            if not os.path.exists('appointment_queue.txt'):
                messagebox.showinfo('No Appointments', 'You are not in any queue.')
                return

            # Get current patient information
            current_patient_name = patient_name.get() or "Unknown"

            # Read queue file
            queue_info = {}
            with open('appointment_queue.txt', 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) >= 6:
                        key = f"{parts[0]}_{parts[1]}"
                        if key not in queue_info:
                            queue_info[key] = []
                        queue_info[key].append({
                            'patient_name': parts[3],
                            'urgency_level': parts[4],
                            'timestamp': parts[5]
                        })

            # Find current patient's queue position
            patient_queues = []
            for queue_key, patients in queue_info.items():
                doctor, time_slot = queue_key.split('_')
                for position, patient in enumerate(patients, 1):
                    if patient['patient_name'] == current_patient_name:
                        patient_queues.append({
                            'doctor': doctor,
                            'time_slot': time_slot,
                            'position': position,
                            'total_patients': len(patients),
                            'urgency_level': patient['urgency_level']
                        })

            # Display queue information
            if not patient_queues:
                messagebox.showinfo('Queue Information', 'You are not in any queue.')
                return

            queue_window = tk.Toplevel(window)
            queue_window.title('Queue Information')
            queue_window.configure(bg='#F8FBFF')
            queue_window.geometry('600x500')
            center_window(queue_window, 600, 500)

            title_frame = tk.Frame(queue_window, bg='#F8FBFF')
            title_frame.pack(fill='x', padx=20, pady=10)

            tk.Label(title_frame, text='📊 Your Queue Positions',
                     font=('Arial', 18, 'bold'), bg='#F8FBFF', fg='#333333').pack()

            text_frame = tk.Frame(queue_window, bg='#FFFFFF', relief='solid', bd=1)
            text_frame.pack(fill='both', expand=True, padx=20, pady=10)

            text_widget = tk.Text(text_frame, font=('Arial', 11), wrap=tk.WORD, padx=10, pady=10)
            scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)

            # Build queue information text
            info_text = f"Patient: {current_patient_name}\n\n"

            for i, queue in enumerate(patient_queues):
                urgency_emoji = {
                    'critical': '🚨',
                    'severe': '😫',
                    'moderate': '😐',
                    'mild': '😊'
                }.get(queue['urgency_level'], '❓')

                info_text += f"🏥 Doctor: {queue['doctor']}\n"
                info_text += f"⏰ Time: {queue['time_slot']}\n"
                info_text += f"📊 Position: {queue['position']} of {queue['total_patients']}\n"
                info_text += f"⚠️ Urgency: {queue['urgency_level']} {urgency_emoji}\n"

                if i < len(patient_queues) - 1:
                    info_text += "─" * 40 + "\n\n"

            # Insert text into text box
            text_widget.insert('1.0', info_text)

            # Set to read-only
            text_widget.config(state=tk.DISABLED)

            # Layout text box and scrollbar
            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

            # Bind mouse wheel to text box
            def _on_mousewheel(event):
                text_widget.yview_scroll(int(-1 * (event.delta / 120)), "units")

            text_widget.bind("<MouseWheel>", _on_mousewheel)
            # For Linux systems
            text_widget.bind("<Button-4>", lambda e: text_widget.yview_scroll(-1, "units"))
            text_widget.bind("<Button-5>", lambda e: text_widget.yview_scroll(1, "units"))

            # Close button
            close_btn = tk.Button(queue_window, text='Close', font=('Arial', 12),
                                  bg='#6C63FF', fg='white', command=queue_window.destroy,
                                  padx=20, pady=8)
            close_btn.pack(pady=10)

        except Exception as e:
            messagebox.showerror('Error', f'Failed to read queue information: {str(e)}')

    # Create action buttons
    create_action_button(button_container, '💾 Save Information', save_patient_info, '#36B37E')
    create_action_button(button_container, '👁️ View Information', show_patient_info, '#4A90E2')
    create_action_button(button_container, '📋 Appointment History', view_appointment_history, '#FF6B6B')
    create_action_button(button_container, '📊 View Queue Position', view_queue_position, '#6C63FF')

    bottom_padding = tk.Frame(scrollable_frame, bg='#F8FBFF', height=20)
    bottom_padding.pack(fill='x')

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def _on_mousewheel(event):
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    # Only bind to current canvas, not all windows
    canvas.bind("<MouseWheel>", _on_mousewheel)

    canvas.bind("<Button-4>", lambda e: canvas.yview_scroll(-1, "units"))
    canvas.bind("<Button-5>", lambda e: canvas.yview_scroll(1, "units"))

    # Read existing information
    read_patient_info()