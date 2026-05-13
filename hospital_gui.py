
import tkinter as tk
from tkinter import messagebox, simpledialog
from Admin import Admin
from Doctor import Doctor
from Patient import Patient

# Initialize Admin and Lists
doctors = [
    Doctor('John', 'Smith', 'Internal Med.'),
    Doctor('Jone', 'Smith', 'Pediatrics'),
    Doctor('Jone', 'Carlos', 'Cardiology')
]
patients = [
    Patient('Sara', 'Smith', 20, '07012345678', 'B1 234', 'Headache'),
    Patient('Mike', 'Jones', 37, '07555551234', 'L2 2AB', 'Cough'),
    Patient('David', 'Smith', 15, '07123456789', 'C1 ABC', 'Stroke')
]
discharged_patients = []
admin = Admin('admin', '123', 'B1 1AB')

def login():
    username = username_entry.get()
    password = password_entry.get()
    with open("admin.txt", "r") as file:
        data = file.readlines()
        if username == data[0].strip() and password == data[1].strip():
            messagebox.showinfo("Login Successful", "Welcome, Admin!")
            open_main_window()
        else:
            messagebox.showerror("Login Failed", "Incorrect username or password")

def open_main_window():
    login_window.destroy()
    main_window = tk.Tk()
    main_window.title("Hospital Management System")
    main_window.geometry("800x600")
    
    tk.Label(main_window, text="Hospital Management Dashboard", font=("Arial", 16)).pack()
    tk.Button(main_window, text="Manage Doctors", command=manage_doctors).pack()
    tk.Button(main_window, text="Manage Patients", command=manage_patients).pack()
    tk.Button(main_window, text="View Reports", command=view_reports).pack()
    tk.Button(main_window, text="Admin Settings", command=admin_settings).pack()
    tk.Button(main_window, text="Exit", command=main_window.quit).pack()
    
    main_window.mainloop()

def register_doctor():
    first_name = simpledialog.askstring("Input", "Enter first name:")
    surname = simpledialog.askstring("Input", "Enter surname:")
    speciality = simpledialog.askstring("Input", "Enter speciality:")
    if first_name and surname and speciality:
        doctors.append(Doctor(first_name, surname, speciality))
        messagebox.showinfo("Success", "Doctor registered successfully!")
    else:
        messagebox.showerror("Error", "All fields are required!")

def manage_doctors():
    doctor_window = tk.Toplevel()
    doctor_window.title("Manage Doctors")
    doctor_window.geometry("600x400")
    tk.Label(doctor_window, text="Doctor Management", font=("Arial", 14)).pack()
    tk.Button(doctor_window, text="Register Doctor", command=register_doctor).pack()
    tk.Button(doctor_window, text="View Doctors", command=view_doctors).pack()
    tk.Button(doctor_window, text="Update Doctor", command=update_doctor).pack()
    tk.Button(doctor_window, text="Delete Doctor", command=delete_doctor).pack()

def view_doctors():
    doctor_list = "\n".join([str(doc) for doc in doctors])
    messagebox.showinfo("Doctors", doctor_list)

def update_doctor():
    doctor_id = simpledialog.askinteger("Input", "Enter doctor ID to update:")
    if doctor_id is not None and 0 <= doctor_id < len(doctors):
        first_name = simpledialog.askstring("Input", "Enter new first name:")
        surname = simpledialog.askstring("Input", "Enter new surname:")
        speciality = simpledialog.askstring("Input", "Enter new speciality:")
        if first_name and surname and speciality:
            doctors[doctor_id].first_name = first_name
            doctors[doctor_id].surname = surname
            doctors[doctor_id].speciality = speciality
            messagebox.showinfo("Success", "Doctor updated successfully!")
        else:
            messagebox.showerror("Error", "All fields are required!")
    else:
        messagebox.showerror("Error", "Invalid doctor ID!")

def delete_doctor():
    doctor_id = simpledialog.askinteger("Input", "Enter doctor ID to delete:")
    if doctor_id is not None and 0 <= doctor_id < len(doctors):
        del doctors[doctor_id]
        messagebox.showinfo("Success", "Doctor deleted successfully!")
    else:
        messagebox.showerror("Error", "Invalid doctor ID!")

def view_patients():
    patient_list = "\n".join([str(patient) for patient in patients])
    messagebox.showinfo("Patients", patient_list)

def assign_doctor():
    admin.assign_doctor_to_patient(patients, doctors)
    messagebox.showinfo("Success", "Doctor assigned successfully!")

def discharge_patient():
    patient_id = simpledialog.askinteger("Input", "Enter patient ID to discharge:")
    if patient_id is not None and 0 <= patient_id < len(patients):
        discharged_patients.append(patients.pop(patient_id))
        messagebox.showinfo("Success", "Patient discharged successfully!")
    else:
        messagebox.showerror("Error", "Invalid patient ID!")

def manage_patients():
    patient_window = tk.Toplevel()
    patient_window.title("Manage Patients")
    patient_window.geometry("600x400")
    tk.Label(patient_window, text="Patient Management", font=("Arial", 14)).pack()
    tk.Button(patient_window, text="View Patients", command=view_patients).pack()
    tk.Button(patient_window, text="Assign Doctor", command=assign_doctor).pack()
    tk.Button(patient_window, text="Discharge Patient", command=discharge_patient).pack()
    tk.Button(patient_window, text="View Discharged Patients", command=view_discharged_patients).pack()

def admin_settings():
    admin_window = tk.Toplevel()
    admin_window.title("Admin Settings")
    admin_window.geometry("600x400")
    tk.Label(admin_window, text="Admin Options", font=("Arial", 14)).pack()
    tk.Button(admin_window, text="Update Admin Details", command=admin.update_details).pack()
    tk.Button(admin_window, text="Relocate Doctor", command=lambda: admin.relocate_doctor(doctors, patients)).pack()
    tk.Button(admin_window, text="Same Family", command=lambda: admin.same_family(patients)).pack()
    tk.Button(admin_window, text="Read Patient Data", command=lambda: admin.read_patient_data("patients.txt")).pack()
    tk.Button(admin_window, text="Load Patients Data", command=lambda: admin.load_patients_data(patients, "patients.txt")).pack()

def view_reports():
    report_window = tk.Toplevel()
    report_window.title("Management Reports")
    report_window.geometry("600x400")
    tk.Label(report_window, text="Hospital Reports", font=("Arial", 14)).pack()
    tk.Button(report_window, text="View Management Report", command=view_management_report).pack()

def view_management_report():
    admin.get_management_report(doctors, patients)

def view_discharged_patients():
    discharged_list = "\n".join([str(patient) for patient in discharged_patients])
    messagebox.showinfo("Discharged Patients", discharged_list)

def view_management_report():
    report_text = ""\
        f"Total Doctors: {len(doctors)}\n" \
        f"Total Patients: {len(patients)}\n" \
        f"Total Discharged Patients: {len(discharged_patients)}\n" \
        "\nDoctor-wise Patient Count:\n" + \
        "\n".join([f"{doc.full_name()} - {len(doc.get_patients())} patients" for doc in doctors])
    messagebox.showinfo("Management Report", report_text)
def admin_settings():
    admin_window = tk.Toplevel()
    admin_window.title("Admin Settings")
    admin_window.geometry("600x400")
    tk.Label(admin_window, text="Admin Options", font=("Arial", 14)).pack()
    
    def update_admin_details():
        new_username = simpledialog.askstring("Update Username", "Enter new username:")
        new_password = simpledialog.askstring("Update Password", "Enter new password:")
        if new_username and new_password:
            with open("admin.txt", "r") as file:
                data = file.readlines()
            data[0] = new_username + '\n'
            data[1] = new_password + '\n'
            with open("admin.txt", "w") as file:
                file.writelines(data)
            messagebox.showinfo("Success", "Admin details updated successfully!")
        else:
            messagebox.showerror("Error", "Both fields are required!")
    def relocate_doctor():
        patient_id = simpledialog.askinteger("Relocate Doctor", "Enter patient ID:")
        doctor_id = simpledialog.askinteger("Relocate Doctor", "Enter new doctor ID:")
        if patient_id and doctor_id:
            if 0 <= patient_id < len(patients) and 0 <= doctor_id < len(doctors):
                patients[patient_id].link(doctors[doctor_id].full_name())
                messagebox.showinfo("Success", f"Patient {patients[patient_id].full_name()} has been relocated to Doctor {doctors[doctor_id].full_name()}.")
            else:
                messagebox.showerror("Error", "Invalid Patient ID or Doctor ID!")
        else:
            messagebox.showerror("Error", "All fields are required!")
    
    def same_family():
        surname = simpledialog.askstring("Same Family", "Enter surname to search:")
        if surname:
            family_members = [str(p) for p in patients if p.get_last_name() == surname]
            messagebox.showinfo("Family Members", "\n".join(family_members) if family_members else "No patients found.")
        else:
            messagebox.showerror("Error", "Surname is required!")
    
    def read_patient_data():
        admin.read_patient_data("patients.txt")
        messagebox.showinfo("Success", "Patient data loaded successfully!")
    
    def load_patients_data():
        admin.load_patients_data(patients, "patients.txt")
        messagebox.showinfo("Success", "Patients data saved successfully!")
    
    tk.Button(admin_window, text="Update Admin Details", command=update_admin_details).pack()
    tk.Button(admin_window, text="Relocate Doctor", command=relocate_doctor).pack()
    tk.Button(admin_window, text="Same Family", command=same_family).pack()
    tk.Button(admin_window, text="Read Patient Data", command=read_patient_data).pack()
    tk.Button(admin_window, text="Load Patients Data", command=load_patients_data).pack()
    admin_window.mainloop()



# Login Window
login_window = tk.Tk()
login_window.title("Admin Login")
login_window.geometry("400x300")

tk.Label(login_window, text="Admin Login", font=("Arial", 16)).pack()
tk.Label(login_window, text="Username:").pack()
username_entry = tk.Entry(login_window)
username_entry.pack()
tk.Label(login_window, text="Password:").pack()
password_entry = tk.Entry(login_window, show="*")
password_entry.pack()
tk.Button(login_window, text="Login", command=login).pack()

if __name__ == "__main__":
    login_window.mainloop()