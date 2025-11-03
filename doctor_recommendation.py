
import tkinter as tk
from tkinter import ttk, messagebox
import re
from collections import Counter


class DoctorRecommendationSystem:
    def __init__(self, doctors_data):
        self.doctors_data = doctors_data
        self.medical_keywords = self.build_medical_keywords()

    def build_medical_keywords(self):
        """Build medical keyword library"""
        medical_keywords = {
            'Cardiology': ['heart', 'chest pain', 'palpitations', 'hypertension', 'blood pressure',
                           'cardiovascular', 'arrhythmia', 'coronary', 'heart attack', 'stroke'],
            'Gastroenterology': ['stomach', 'abdominal pain', 'digestion', 'diarrhea', 'constipation',
                                 'indigestion', 'gastritis', 'ulcer', 'bowel', 'liver'],
            'Respiratory Medicine': ['cough', 'asthma', 'pneumonia', 'bronchitis', 'breathing', 'shortness of breath',
                                     'wheezing', 'lung', 'respiratory', 'chest infection'],
            'Neurology': ['headache', 'dizziness', 'insomnia', 'epilepsy', 'stroke', 'nerve pain',
                          'migraine', 'memory', 'seizure', 'brain'],
            'Orthopedics': ['fracture', 'arthritis', 'back pain', 'neck pain', 'joint pain', 'bone',
                            'spine', 'disc', 'osteoporosis', 'sports injury'],
            'Pediatric Medicine': ['child', 'children', 'baby', 'infant', 'development', 'growth',
                                   'pediatric', 'kids', 'newborn', 'child health'],
            'Gynecology': ['menstrual', 'gynecology', 'uterus', 'ovary', 'breast', 'pregnancy',
                           'delivery', 'menopause', 'female', 'reproductive'],
            'Ophthalmology': ['eye', 'vision', 'myopia', 'cataract', 'glaucoma', 'eye pain',
                              'blurred vision', 'retina', 'conjunctivitis'],
            'ENT': ['ear', 'nose', 'throat', 'hearing', 'sinus', 'tonsillitis', 'otitis',
                    'rhinitis', 'pharyngitis', 'vertigo'],
            'Dermatology': ['rash', 'eczema', 'dermatitis', 'acne', 'allergy', 'itching',
                            'skin', 'psoriasis', 'hives', 'allergic'],
            'Emergency Medicine': ['emergency', 'trauma', 'bleeding', 'unconscious', 'poisoning', 'high fever',
                                   'acute', 'critical', 'severe pain', 'accident'],
        }
        return medical_keywords

    def extract_keywords(self, symptom_description):
        """Extract keywords from symptom description"""
        text = symptom_description.lower()
        text = re.sub(r'[^\w\s]', ' ', text)

        words = text.split()

        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'with', 'by',
                      'my', 'i', 'me', 'this', 'that', 'these', 'those', 'is', 'are', 'was', 'were', 'be', 'been',
                      'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may', 'might',
                      'very', 'really', 'quite', 'some', 'any', 'all', 'every', 'each'}

        filtered_words = [word for word in words if word not in stop_words and len(word) > 2]

        matched_keywords = []
        for category, keywords in self.medical_keywords.items():
            for keyword in keywords:
                if any(keyword in word or word in keyword for word in filtered_words):
                    matched_keywords.append(category)
                elif ' ' in keyword and keyword in text:
                    matched_keywords.append(category)

        return list(set(matched_keywords))

    def calculate_specialty_match(self, doctor, keywords):
        """Calculate matching degree between doctor's specialty and symptom keywords"""
        specialty = doctor['specialty'].lower()
        department = doctor['department'].lower()
        sub_department = doctor['sub_department'].lower()

        match_score = 0

        for keyword in keywords:
            keyword_lower = keyword.lower()
            if keyword_lower in specialty:
                match_score += 3
            elif keyword_lower in sub_department:
                match_score += 2
            elif keyword_lower in department:
                match_score += 1

        return match_score

    def calculate_urgency_level_score(self, doctor, urgency_level):
        """Calculate matching degree of doctor level based on condition severity"""
        level_weights = {
            'Resident': 1,
            'Attending': 2,
            'Associate Chief': 3,
            'Chief': 4
        }

        urgency_weights = {
            'mild': 1,
            'moderate': 2,
            'severe': 3,
            'critical': 4
        }

        doctor_level_weight = level_weights.get(doctor['level_short'], 1)
        urgency_weight = urgency_weights.get(urgency_level, 1)

        level_match = 5 - abs(doctor_level_weight - urgency_weight)
        return max(level_match, 0)

    def calculate_experience_score(self, doctor):
        """Calculate doctor experience score"""
        try:
            experience_years = int(doctor['experience'].replace(' years', ''))
            return min(experience_years / 8, 5)
        except:
            return 2.5

    def calculate_availability_score(self, doctor):
        """Calculate doctor availability score"""
        schedule = doctor['schedule']
        work_days = sum(1 for day in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
                        if schedule.get(day, 'rest') != 'rest')
        return work_days / 2

    def recommend_doctors(self, symptom_description, urgency_level, top_n=5):
        """Main function for recommending doctors"""
        keywords = self.extract_keywords(symptom_description)

        print(f"Input symptoms: {symptom_description}")
        print(f"Extracted keywords: {keywords}")
        print(f"Urgency level: {urgency_level}")
        print(f"Total doctors: {len(self.doctors_data)}")

        if not keywords:
            return [], "No relevant medical keywords found in your description. Please provide more specific symptoms."

        doctor_scores = []
        for doctor in self.doctors_data:
            # Calculate various scores (limited to 0-1 range)
            specialty_score = min(self.calculate_specialty_match(doctor, keywords) / 10, 1.0)
            urgency_score = min(self.calculate_urgency_level_score(doctor, urgency_level) / 5, 1.0)
            experience_score = min(self.calculate_experience_score(doctor) / 5, 1.0)
            availability_score = min(self.calculate_availability_score(doctor) / 3.5, 1.0)

            # Apply weights and calculate total score (limited to 0-10 points)
            specialty_weighted = specialty_score * 4
            urgency_weighted = urgency_score * 3
            experience_weighted = experience_score * 2
            availability_weighted = availability_score * 1

            total_score = min(specialty_weighted + urgency_weighted + experience_weighted + availability_weighted, 10.0)

            doctor_scores.append({
                'doctor': doctor,
                'total_score': total_score,
                'specialty_score': specialty_score * 10,
                'urgency_score': urgency_score * 10,
                'experience_score': experience_score * 10,
                'availability_score': availability_score * 10,
                'matched_keywords': keywords
            })

        doctor_scores.sort(key=lambda x: x['total_score'], reverse=True)
        recommended_doctors = doctor_scores[:top_n]

        if recommended_doctors:
            reason = f"Based on your symptoms related to: {', '.join(keywords)}. "
            reason += f"Considering the {urgency_level} condition, we recommend doctors with relevant expertise."
        else:
            reason = "No suitable doctors found for your symptoms."

        return recommended_doctors, reason


def center_window(window, width, height):

    window.update_idletasks()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f"{width}x{height}+{x}+{y}")


def create_hover_effect(button, normal_color, hover_color):

    def on_enter(e):
        button['bg'] = hover_color

    def on_leave(e):
        button['bg'] = normal_color

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


class RecommendationGUI:
    def __init__(self, parent, doctors_data):
        self.parent = parent
        # Use passed doctor data
        self.recommendation_system = DoctorRecommendationSystem(doctors_data)
        self.create_gui()

    def create_gui(self):
        """Create recommendation system GUI"""
        self.window = tk.Toplevel(self.parent)
        self.window.title('Intelligent Doctor Recommendation System')
        self.window.configure(bg='#F8FBFF')
        self.window.geometry('1000x700')
        center_window(self.window, 1000, 700)

        # Title area
        header_frame = tk.Frame(self.window, bg='#FF6B6B', height=120)
        header_frame.pack(fill='x', pady=(0, 20))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame, text='🎯 Intelligent Doctor Recommendation',
                               font=('Arial', 24, 'bold'), bg='#FF6B6B', fg='white',
                               pady=30)
        title_label.pack(expand=True)

        # Main content area
        content_frame = tk.Frame(self.window, bg='#F8FBFF')
        content_frame.pack(fill='both', expand=True, padx=50, pady=20)

        # Symptom description
        symptom_frame = tk.Frame(content_frame, bg='#F8FBFF')
        symptom_frame.pack(fill='x', pady=15)

        tk.Label(symptom_frame, text='Describe Your Symptoms (in English):',
                 font=('Arial', 14, 'bold'), bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 10))

        self.symptom_text = tk.Text(symptom_frame, height=5, font=('Arial', 12),
                                    relief='solid', bd=1)
        self.symptom_text.pack(fill='x', pady=5)

        example_text = "💡 Example: I have been experiencing chest pain and shortness of breath for 3 days."
        example_label = tk.Label(symptom_frame, text=example_text, font=('Arial', 10),
                                 bg='#F8FBFF', fg='#666666')
        example_label.pack(anchor='w', pady=(5, 0))

        # Condition severity
        urgency_frame = tk.Frame(content_frame, bg='#F8FBFF')
        urgency_frame.pack(fill='x', pady=15)

        tk.Label(urgency_frame, text='Condition Severity:',
                 font=('Arial', 14, 'bold'), bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 10))

        self.urgency_var = tk.StringVar(value='moderate')

        urgency_options = [
            ('😊 Mild (minor discomfort)', 'mild'),
            ('😐 Moderate (affecting daily activities)', 'moderate'),
            ('😫 Severe (significant impact)', 'severe'),
            ('🚨 Critical (emergency situation)', 'critical')
        ]

        for text, value in urgency_options:
            radio_frame = tk.Frame(urgency_frame, bg='#F8FBFF')
            radio_frame.pack(fill='x', pady=2)

            tk.Radiobutton(radio_frame, text=text, variable=self.urgency_var,
                           value=value, font=('Arial', 12), bg='#F8FBFF', fg='#333333',
                           selectcolor='#FF6B6B').pack(anchor='w')

        # Recommendation button
        recommend_btn = tk.Button(content_frame, text='🔍 Find Recommended Doctors',
                                  font=('Arial', 16, 'bold'), bg='#FF6B6B', fg='white',
                                  command=self.get_recommendations, pady=12,
                                  cursor='hand2', bd=0)
        recommend_btn.pack(pady=20)
        create_hover_effect(recommend_btn, '#FF6B6B', '#E05555')

    def get_recommendations(self):
        """Get recommendation results and display in new window"""
        symptom_description = self.symptom_text.get('1.0', tk.END).strip()
        urgency_level = self.urgency_var.get()

        if not symptom_description:
            messagebox.showwarning('Input Error', 'Please describe your symptoms.')
            return

        # Get recommendation results
        recommended_doctors, reason = self.recommendation_system.recommend_doctors(
            symptom_description, urgency_level
        )

        print(f"Found {len(recommended_doctors)} recommended doctors")
        print(f"Reason: {reason}")

        # Create result display window
        self.create_result_window(recommended_doctors, reason)

    def create_result_window(self, recommended_doctors, reason):
        """Create result display window"""
        result_window = tk.Toplevel(self.window)
        result_window.title('Recommended Doctors')
        result_window.configure(bg='#F8FBFF')
        result_window.geometry('900x800')
        center_window(result_window, 900, 800)

        header_frame = tk.Frame(result_window, bg='#4A90E2', height=80)
        header_frame.pack(fill='x', pady=(0, 15))
        header_frame.pack_propagate(False)

        title_label = tk.Label(header_frame, text='👨‍⚕️ Recommended Doctors',
                               font=('Arial', 20, 'bold'), bg='#4A90E2', fg='white', pady=20)
        title_label.pack(expand=True)

        # Recommendation reason
        reason_frame = tk.Frame(result_window, bg='#E8F5E8', relief='solid', bd=1)
        reason_frame.pack(fill='x', padx=20, pady=10)

        reason_label = tk.Label(reason_frame, text=reason, font=('Arial', 12),
                                bg='#E8F5E8', fg='#2E7D32', wraplength=800)
        reason_label.pack(pady=15)

        if not recommended_doctors:
            # No recommendation results case
            no_result_frame = tk.Frame(result_window, bg='#FFEBEE', relief='solid', bd=1)
            no_result_frame.pack(fill='x', padx=20, pady=20)

            tk.Label(no_result_frame, text=reason, font=('Arial', 14),
                     bg='#FFEBEE', fg='#C62828', wraplength=800).pack(pady=20)
            return

        # Create scroll area to display doctor recommendations
        main_frame = tk.Frame(result_window, bg='#F8FBFF')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)

        canvas = tk.Canvas(main_frame, bg='#F8FBFF', highlightthickness=0)
        scrollbar = tk.Scrollbar(main_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#F8FBFF')

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Display each recommended doctor
        for i, rec in enumerate(recommended_doctors):
            doctor = rec['doctor']

            # Doctor card
            doctor_card = tk.Frame(scrollable_frame, bg='white', relief='raised', bd=1)
            doctor_card.pack(fill='x', padx=10, pady=8)

            # Doctor basic information
            info_frame = tk.Frame(doctor_card, bg='white')
            info_frame.pack(fill='x', padx=15, pady=10)

            # Rank color
            rank_color = '#FFD700' if i == 0 else '#C0C0C0' if i == 1 else '#CD7F32' if i == 2 else '#6C63FF'

            rank_label = tk.Label(info_frame, text=f'#{i + 1}', font=('Arial', 16, 'bold'),
                                  bg='white', fg=rank_color, width=4)
            rank_label.pack(side='left', padx=(0, 10))

            # Use updated field names
            info_text = f"👨‍⚕️ Dr. {doctor['name']} - {doctor['level_short']}\n"
            info_text += f"🏥 {doctor['department']} - {doctor['sub_department']}\n"
            info_text += f"💼 {doctor['specialty']}\n"
            info_text += f"📅 {doctor['experience']}\n"
            info_text += f"⭐ Match Score: {rec['total_score']:.1f}/10"

            info_label = tk.Label(info_frame, text=info_text, font=('Arial', 12),
                                  bg='white', fg='#333333', justify='left')
            info_label.pack(side='left', fill='x', expand=True)

            # Score details
            score_frame = tk.Frame(doctor_card, bg='#F8F9FA')
            score_frame.pack(fill='x', padx=15, pady=(0, 10))

            # In create_result_window method, update score details display
            score_text = f"Specialty: {rec['specialty_score']:.1f}/10 ⭐ | "
            score_text += f"Urgency: {rec['urgency_score']:.1f}/10 ⚡ | "
            score_text += f"Experience: {rec['experience_score']:.1f}/10 📊 | "
            score_text += f"Availability: {rec['availability_score']:.1f}/10 📅"

            score_label = tk.Label(score_frame, text=score_text, font=('Arial', 10),
                                   bg='#F8F9FA', fg='#666666')
            score_label.pack(anchor='w', padx=10, pady=5)

            # Button area
            button_frame = tk.Frame(doctor_card, bg='white')
            button_frame.pack(fill='x', padx=15, pady=(0, 10))

            schedule_btn = tk.Button(button_frame, text='View Schedule 📅',
                                     font=('Arial', 10, 'bold'), bg='#6C63FF', fg='white',
                                     command=lambda d=doctor: self.show_schedule(d),
                                     padx=15, pady=5, cursor='hand2', bd=0)
            schedule_btn.pack(side='right', padx=5)
            create_hover_effect(schedule_btn, '#6C63FF', '#554FD8')

            # Appointment button
            appointment_btn = tk.Button(button_frame, text='Make Appointment 🗓️',
                                        font=('Arial', 10, 'bold'), bg='#36B37E', fg='white',
                                        command=lambda d=doctor: self.make_appointment(d),
                                        padx=15, pady=5, cursor='hand2', bd=0)
            appointment_btn.pack(side='right', padx=5)
            create_hover_effect(appointment_btn, '#36B37E', '#2A8C63')

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bind mouse wheel
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

        canvas.bind_all("<MouseWheel>", _on_mousewheel)

    def make_appointment(self, doctor):
        """Jump to appointment system"""
        try:
            # Close recommendation window
            self.window.destroy()

            # Import and call appointment system
            from AppointmentApp import AppointmentApp
            appointment_app = AppointmentApp(self.parent)

        except Exception as e:
            messagebox.showerror('Error', f'Failed to open appointment system: {str(e)}')

    def show_schedule(self, doctor):
        """Show doctor schedule"""
        schedule_window = tk.Toplevel(self.window)
        schedule_window.title(f"Dr. {doctor['name']} - Schedule")
        schedule_window.configure(bg='#F8FBFF')
        schedule_window.geometry('600x400')
        center_window(schedule_window, 800, 600)

        # Doctor information
        info_frame = tk.Frame(schedule_window, bg='white', relief='raised', bd=1)
        info_frame.pack(fill='x', padx=20, pady=15)

        info_label = tk.Label(info_frame,
                              text=f"👨‍⚕️ Dr. {doctor['name']}\n{doctor['department']} - {doctor['sub_department']}",
                              font=('Arial', 14, 'bold'), bg='white', fg='#333333')
        info_label.pack(pady=10)

        # Schedule table
        schedule_frame = tk.Frame(schedule_window, bg='#F8FBFF')
        schedule_frame.pack(fill='both', expand=True, padx=20, pady=10)

        tk.Label(schedule_frame, text='Weekly Schedule:', font=('Arial', 14, 'bold'),
                 bg='#F8FBFF', fg='#333333').pack(anchor='w', pady=(0, 10))

        # Create schedule table
        table_frame = tk.Frame(schedule_frame, bg='#FFFFFF', relief='solid', bd=1)
        table_frame.pack(fill='both', expand=True)

        header_frame = tk.Frame(table_frame, bg='#6C63FF')
        header_frame.pack(fill='x')

        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        for day in days:
            cell = tk.Label(header_frame, text=day, font=('Arial', 11, 'bold'),
                            bg='#6C63FF', fg='white', width=10, height=2)
            cell.pack(side='left', padx=1, pady=1)

        # Schedule content
        content_frame = tk.Frame(table_frame, bg='#FFFFFF')
        content_frame.pack(fill='x')

        for day in days:
            schedule_time = doctor['schedule'].get(day, 'rest')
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
                            bg=bg_color, fg=fg_color, width=11, height=5,
                            wraplength=100, justify='center')
            cell.pack(side='left', padx=1, pady=1)

        # Close button
        close_btn = tk.Button(schedule_window, text='Close', font=('Arial', 12),
                              bg='#6C63FF', fg='white', command=schedule_window.destroy,
                              padx=20, pady=8, cursor='hand2', bd=0)
        close_btn.pack(pady=15)
        create_hover_effect(close_btn, '#6C63FF', '#554FD8')