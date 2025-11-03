This project is a desktop application developed using Python's tkinter library. It aims to provide a comprehensive hospital service platform that integrates doctor information management, intelligent recommendation, online appointment scheduling, and a patient personal information center.

NOTICE: The project used GUI applications.

file structure:
├── app.py                    # Main application
├── AppointmentApp.py         # Appointment system
├── doctor_info.py           # Doctor information module
├── doctor_recommendation.py # Intelligent recommendation system
├── personal_center.py       # Personal center module
└── README.md               # This file

System Features:
1. Smart Queue Management
-Priority-based scheduling by condition severity
-Emergency cases receive immediate attention
-Fair queuing within the same priority level

2. Doctor Matching Algorithm---a Multi-dimensional scoring system:
-Specialty relevance (40%)
-Urgency level matching (30%)
-Experience (20%)
-Availability (10%)
-Can jump directly to recommended doctor appointment interface

3. Detailed Patient Center and Doctor Information:
-All doctor information are randomly generated
-Allows patients to input and save personal details (Name, Age, Gender, Drug Allergy History) to the patient_info.txt file. 
-Provides functions to view Appointment History (read from appointments.txt) and Current Queue Position.

Starting the System：
Run python app.py to launch the main application，and it will display 4 main modules：

1. Making Appointments：
Click "📅 Make Appointment" from the main menu
Describe your symptoms in detail
Select condition severity level
Choose a doctor and available time slot
Submit to join the appointment queue

2. Using Intelligent Recommendations
Click "🎯 Intelligent Recommendation"
Describe your symptoms in English
Select your condition severity
Get personalized doctor recommendations
Book appointments directly from recommendations

3. Managing Personal Information
Access "👤 Personal Center" to update your profile
Save personal details and medical history
View appointment history and current queue positions

4. 💾 Data Storage
The system uses text files for data persistence:
patient_info.txt - Stores patient personal information
appointments.txt - Records appointment history
appointment_queue.txt - Manages current appointment queues