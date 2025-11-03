import tkinter as tk
from tkinter import ttk, messagebox
import random
_doctors_cache = None

def get_doctors_data():
    """Get doctor data, ensure consistency throughout application session"""
    global _doctors_cache
    if _doctors_cache is None:
        _doctors_cache = generate_doctors()
    return _doctors_cache

def clear_doctors_cache():
    """Clear doctor data cache"""
    global _doctors_cache
    _doctors_cache = None

departments = {
    'Internal Medicine': ['Cardiology', 'Gastroenterology', 'Respiratory Medicine', 'Neurology'],
    'Surgery': ['General Surgery', 'Orthopedics', 'Neurosurgery', 'Cardiothoracic Surgery'],
    'Pediatrics': ['Pediatric Medicine', 'Pediatric Surgery', 'Neonatology', 'Child Health'],
    'Obstetrics & Gynecology': ['Gynecology', 'Obstetrics', 'Family Planning', 'Reproductive Medicine'],
    'ENT & Ophthalmology': ['Ophthalmology', 'ENT', 'Dentistry', 'Dermatology'],
    'Emergency Medicine': ['Emergency Internal Medicine', 'Emergency Surgery', 'Intensive Care'],
}

doctor_levels = ['Resident Physician', 'Attending Physician', 'Associate Chief Physician', 'Chief Physician']

level_mapping = {
    'Resident Physician': 'Resident',
    'Attending Physician': 'Attending',
    'Associate Chief Physician': 'Associate Chief',
    'Chief Physician': 'Chief'
}


def generate_doctors():
    """Generate doctor information randomly"""
    doctors = []

    specialty_mapping = {
        'Cardiology': ['Heart Disease Treatment', 'Hypertension', 'Arrhythmia', 'Coronary Heart Disease'],
        'Gastroenterology': ['Digestive System Diseases', 'Gastritis', 'Ulcer Treatment', 'Endoscopy'],
        'Respiratory Medicine': ['Respiratory Diseases', 'Asthma', 'Pneumonia', 'Bronchitis'],
        'Neurology': ['Neurological Diseases', 'Headache', 'Epilepsy', 'Stroke'],
        'General Surgery': ['Trauma Surgery', 'Minimally Invasive Surgery', 'Gastrointestinal Surgery'],
        'Orthopedics': ['Joint Replacement', 'Fracture Treatment', 'Spine Surgery', 'Sports Medicine'],
        'Neurosurgery': ['Brain Surgery', 'Spinal Surgery', 'Neurotrauma'],
        'Cardiothoracic Surgery': ['Heart Surgery', 'Lung Surgery', 'Vascular Surgery'],
        'Pediatric Medicine': ['Common Childhood Diseases', 'Child Development', 'Vaccination'],
        'Pediatric Surgery': ['Pediatric Surgery', 'Congenital Defects', 'Pediatric Trauma'],
        'Neonatology': ['Newborn Care', 'Premature Infants', 'Neonatal Diseases'],
        'Child Health': ['Child Development', 'Nutrition Guidance', 'Growth Monitoring'],
        'Gynecology': ['Gynecological Tumors', 'Menstrual Disorders', 'Gynecological Inflammation'],
        'Obstetrics': ['High-risk Pregnancy', 'Delivery Care', 'Prenatal Diagnosis'],
        'Family Planning': ['Contraception', 'Infertility', 'Reproductive Health'],
        'Reproductive Medicine': ['Infertility Treatment', 'IVF', 'Reproductive Endocrinology'],
        'Ophthalmology': ['Cataract Surgery', 'Glaucoma', 'Refractive Surgery', 'Retinal Diseases'],
        'ENT': ['Hearing Restoration', 'Sinusitis', 'Tonsillitis', 'Vertigo'],
        'Dentistry': ['Dental Restoration', 'Orthodontics', 'Oral Surgery', 'Periodontics'],
        'Dermatology': ['Skin Diseases', 'Cosmetic Dermatology', 'Allergy', 'Psoriasis'],
        'Emergency Internal Medicine': ['Acute Diseases', 'Poisoning', 'Critical Care'],
        'Emergency Surgery': ['Trauma', 'Acute Abdomen', 'Emergency Surgery'],
        'Intensive Care': ['ICU Care', 'Life Support', 'Critical Monitoring'],
    }

    for dept, sub_depts in departments.items():
        for sub_dept in sub_depts:
            num_doctors = random.randint(2, 4)
            for i in range(num_doctors):
                level = random.choice(doctor_levels)

                # Set age and experience based on level
                if level == 'Resident Physician':
                    age = random.randint(28, 35)
                    experience = random.randint(1, 5)
                elif level == 'Attending Physician':
                    age = random.randint(36, 45)
                    experience = random.randint(6, 15)
                elif level == 'Associate Chief Physician':
                    age = random.randint(46, 55)
                    experience = random.randint(16, 25)
                else:
                    age = random.randint(56, 65)
                    experience = random.randint(26, 40)

                # Generate doctor name
                first_names = ['James', 'John', 'Robert', 'Michael', 'William', 'David',
                               'Richard', 'Charles', 'Joseph', 'Thomas', 'Mary', 'Patricia',
                               'Jennifer', 'Linda', 'Elizabeth', 'Barbara', 'Susan', 'Jessica',
                               'Sarah', 'Karen', 'Nancy', 'Lisa', 'Betty', 'Helen']
                last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Miller',
                              'Davis', 'Garcia', 'Rodriguez', 'Wilson', 'Lee', 'Wang',
                              'Chen', 'Kim', 'Singh', 'Ali', 'Taylor', 'Anderson']

                doctor = {
                    'name': f"{random.choice(first_names)} {random.choice(last_names)}",
                    'age': age,
                    'department': dept,
                    'sub_department': sub_dept,
                    'level': level,
                    'level_short': level_mapping[level],
                    'experience': f'{experience} years',
                    'specialty': random.choice(specialty_mapping.get(sub_dept, ['General Medicine'])),
                    'schedule': generate_schedule()
                }
                doctors.append(doctor)
    return doctors


def generate_schedule():
    """Generate doctor schedule"""
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    schedule = {}
    work_days = random.sample(days, 5)  # Randomly select 5 work days

    for day in days:
        if day in work_days:
            shifts = []
            if random.random() > 0.3:  # 70% probability of morning shift
                shifts.append(f'Morning {random.randint(8, 9)}:00-12:00')
            if random.random() > 0.3:  # 70% probability of afternoon shift
                shifts.append(f'Afternoon {random.randint(14, 15)}:00-18:00')
            schedule[day] = ' / '.join(shifts) if shifts else 'rest'
        else:
            schedule[day] = 'rest'
    return schedule


def center_window(window, width, height):
    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")


def create_hover_effect(button, normal_color, hover_color):
    """Create button hover effect"""
    def on_enter(e):
        button['bg'] = hover_color

    def on_leave(e):
        button['bg'] = normal_color

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


def show_doctor_info():
    """Show doctor information page"""
    doctors_data = get_doctors_data()
    window = tk.Toplevel()
    window.title('Doctor Information')
    window.configure(bg='#F8FBFF')
    window.geometry('1200x700')
    window.resizable(True, True)

    center_window(window, 1200, 700)

    header_frame = tk.Frame(window, bg='#4A90E2', height=120)
    header_frame.pack(fill='x', pady=(0, 20))
    header_frame.pack_propagate(False)

    title_label = tk.Label(header_frame, text='👨‍⚕️ Doctor Information',
                           font=('Arial', 24, 'bold'), bg='#4A90E2', fg='white',
                           pady=30)
    title_label.pack(expand=True)

    # Filter frame
    filter_frame = tk.Frame(window, bg='#F8FBFF')
    filter_frame.pack(fill='x', padx=50, pady=15)

    # Department filter
    dept_frame = tk.Frame(filter_frame, bg='#F8FBFF')
    dept_frame.pack(side='left', padx=10)

    tk.Label(dept_frame, text='Department:', font=('Arial', 12, 'bold'),
             bg='#F8FBFF', fg='#333333').pack(anchor='w')

    dept_var = tk.StringVar()
    dept_combo = ttk.Combobox(dept_frame, textvariable=dept_var,
                              font=('Arial', 11), width=20, state='readonly')
    dept_combo['values'] = ['All'] + list(departments.keys())
    dept_combo.set('All')
    dept_combo.pack(pady=5)

    # Level filter
    level_frame = tk.Frame(filter_frame, bg='#F8FBFF')
    level_frame.pack(side='left', padx=20)

    tk.Label(level_frame, text='Level:', font=('Arial', 12, 'bold'),
             bg='#F8FBFF', fg='#333333').pack(anchor='w')

    level_var = tk.StringVar()
    level_combo = ttk.Combobox(level_frame, textvariable=level_var,
                               font=('Arial', 11), width=20, state='readonly')
    level_combo['values'] = ['All'] + doctor_levels
    level_combo.set('All')
    level_combo.pack(pady=5)

    # Currently displayed doctor list
    current_doctors = doctors_data.copy()

    def filter_doctors():
        nonlocal current_doctors
        selected_dept = dept_var.get()
        selected_level = level_var.get()

        filtered_doctors = doctors_data
        if selected_dept != 'All':
            filtered_doctors = [d for d in filtered_doctors if d['department'] == selected_dept]
        if selected_level != 'All':
            filtered_doctors = [d for d in filtered_doctors if d['level'] == selected_level]

        current_doctors = filtered_doctors
        display_doctors(filtered_doctors)

    filter_btn = tk.Button(filter_frame, text='🔍 Filter', font=('Arial', 12, 'bold'),
                           bg='#6C63FF', fg='white', command=filter_doctors,
                           padx=20, pady=8, cursor='hand2', bd=0)
    filter_btn.pack(side='left', padx=20)
    create_hover_effect(filter_btn, '#6C63FF', '#554FD8')

    # Create table container
    table_container = tk.Frame(window, bg='#F8FBFF')
    table_container.pack(fill='both', expand=True, padx=50, pady=10)

    # Create Treeview frame
    tree_frame = tk.Frame(table_container, bg='#F8FBFF')
    tree_frame.pack(fill='both', expand=True)

    columns = ('name', 'age', 'level', 'department', 'sub_department', 'experience', 'specialty')
    tree = ttk.Treeview(tree_frame, columns=columns, show='headings', height=15)

    # Define headers
    tree.heading('name', text='Name')
    tree.heading('age', text='Age')
    tree.heading('level', text='Level')
    tree.heading('department', text='Department')
    tree.heading('sub_department', text='Sub-Department')
    tree.heading('experience', text='Experience')
    tree.heading('specialty', text='Specialty')

    tree.column('name', width=150, minwidth=150)
    tree.column('age', width=80, minwidth=80)
    tree.column('level', width=150, minwidth=150)
    tree.column('department', width=180, minwidth=180)
    tree.column('sub_department', width=180, minwidth=180)
    tree.column('experience', width=120, minwidth=120)
    tree.column('specialty', width=250, minwidth=250)

    # Create scrollbar
    scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    # Layout Treeview and scrollbar
    tree.grid(row=0, column=0, sticky='nsew')
    scrollbar.grid(row=0, column=1, sticky='ns')

    # Configure grid weights
    tree_frame.grid_rowconfigure(0, weight=1)
    tree_frame.grid_columnconfigure(0, weight=1)

    def display_doctors(doctors_list):
        """Display doctor list in table"""
        for item in tree.get_children():
            tree.delete(item)

        for doctor in doctors_list:
            tree.insert('', tk.END,
                        values=(
                            f"Dr. {doctor['name']}",
                            doctor['age'],
                            doctor['level'],
                            doctor['department'],
                            doctor['sub_department'],
                            doctor['experience'],
                            doctor['specialty']
                        ))

    def on_item_double_click(event):
        """Handle table item double click event"""
        selected_item = tree.selection()
        if not selected_item:
            return

        item = selected_item[0]

        item_values = tree.item(item, 'values')
        if not item_values:
            return

        doctor_name = item_values[0].replace("Dr. ", "")
        doctor_age = int(item_values[1])
        doctor_department = item_values[3]
        doctor_sub_department = item_values[4]
        # Find matching doctor from currently displayed doctor list
        matching_doctors = [
            doctor for doctor in current_doctors
            if (doctor['name'] == doctor_name and
                doctor['age'] == doctor_age and
                doctor['department'] == doctor_department and
                doctor['sub_department'] == doctor_sub_department)
        ]

        if matching_doctors:
            show_doctor_detail(matching_doctors[0])
        else:
            messagebox.showwarning("Not Found", "Could not find detailed information for this doctor.")

    tree.bind('<Double-1>', on_item_double_click)

    def show_doctor_detail(doctor):
        """Show doctor detailed information"""
        detail_window = tk.Toplevel(window)
        detail_window.title(f'Dr. {doctor["name"]} - Details')
        detail_window.configure(bg='#F8FBFF')
        detail_window.geometry('850x600')
        center_window(detail_window, 850, 600)

        # Doctor basic information card
        info_card = tk.Frame(detail_window, bg='white', relief='raised', bd=1)
        info_card.pack(fill='x', padx=20, pady=20)

        info_text = f"""👨‍⚕️ Dr. {doctor['name']}

• 🎂 Age: {doctor['age']} years old
• 📊 Level: {doctor['level']}
• 🏥 Department: {doctor['department']} - {doctor['sub_department']}
• 📅 Experience: {doctor['experience']}
• 💼 Specialty: {doctor['specialty']}"""

        info_label = tk.Label(info_card, text=info_text, font=('Arial', 12),
                              bg='white', fg='#333333', justify='left')
        info_label.pack(anchor='w', padx=20, pady=20)

        # Schedule information
        schedule_frame = tk.Frame(detail_window, bg='#F8FBFF')
        schedule_frame.pack(fill='both', expand=True, padx=20, pady=10)

        tk.Label(schedule_frame, text='📅 Weekly Schedule:', font=('Arial', 16, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 10))

        schedule_table = tk.Frame(schedule_frame, bg='#FFFFFF', relief='solid', bd=1)
        schedule_table.pack(fill='both', expand=True, pady=10)

        header_frame = tk.Frame(schedule_table, bg='#4A90E2')
        header_frame.pack(fill='x')

        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        for day in days:
            cell = tk.Label(header_frame, text=day, font=('Arial', 11, 'bold'),
                            bg='#4A90E2', fg='white', width=12, height=2)
            cell.pack(side='left', padx=1, pady=1)

        content_frame = tk.Frame(schedule_table, bg='#FFFFFF')
        content_frame.pack(fill='x')

        for day in days:
            schedule_time = doctor['schedule'][day]
            if schedule_time != 'rest':
                bg_color = '#E8F5E8'
                fg_color = '#2E7D32'
                emoji = '✅'
            else:
                bg_color = '#FFEBEE'
                fg_color = '#C62828'
                emoji = '❌'

            cell_text = f"{emoji}\n{schedule_time}" if schedule_time != 'rest' else f"{emoji}\nDay Off"
            cell = tk.Label(content_frame, text=cell_text, font=('Arial', 10),
                            bg=bg_color, fg=fg_color, width=14, height=5,
                            wraplength=100, justify='center')
            cell.pack(side='left', padx=1, pady=1)

        # Close button
        close_btn = tk.Button(detail_window, text='Close', font=('Arial', 12),
                              bg='#6C63FF', fg='white', command=detail_window.destroy,
                              padx=20, pady=8, cursor='hand2', bd=0)
        close_btn.pack(pady=20)
        create_hover_effect(close_btn, '#6C63FF', '#554FD8')
    # Initial display of all doctors
    display_doctors(doctors_data)