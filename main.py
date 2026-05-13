# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient
from hospital_gui import login_window

# Start the GUI
login_window.mainloop()

def main():
    """
    the main function to be ran when the program runs
    """

    # Initialising the actors
    admin = Admin('admin','123','B1 1AB') # username is 'admin', password is '123'
    doctors = [Doctor('John','Smith','Internal Med.'), Doctor('Jone','Smith','Pediatrics'), Doctor('Jone','Carlos','Cardiology')]
    patients = [Patient('Sara','Smith', 20, '07012345678','B1 234','Headache'), Patient('Mike','Jones', 37,'07555551234','L2 2AB','Cough'), Patient('Daivd','Smith', 15, '07123456789','C1 ABC','Stroke')]
    discharged_patients = []

    # keep trying to login tell the login details are correct
    while True:
        if admin.login():
            running = True # allow the program to run
            break
        else:
            print('Incorrect username or password.')

    while running:
        # print the menu
        print('Choose the operation:')
        print(' 1- Register/view/update/delete doctor')
        print(' 2- Discharge patients')
        print(' 3- View discharged patient')
        print(' 4- Assign doctor to a patient')
        print(' 5- Update admin detais')
        print(' 6- View patients')
        print(' 7- Relocate doctor')
        print(' 8- Same family')
        print(' 9- Management report')
        print(' 10- Read patient data')
        print(' 11- Load patients data')
        print(' 12- Quit')


        # get the option
        op = input('Option: ')

        if op == '1':
            # 1- Register/view/update/delete doctor
         #ToDo1
          admin.doctor_management(doctors)

        elif op == '2':
            # 2- View or discharge patients
            #ToDo2
            

            while True:
                op = input('Do you want to discharge a patient(Y/N):').lower()
                # admin.discharge_patients(patients, discharged_patients)

                if op == 'yes' or op == 'y':
                    #ToDo3
                    admin.discharge_patients(patients, discharged_patients)

                elif op == 'no' or op == 'n':
                    break

                # unexpected entry
                else:
                    print('Please answer by yes or no.')
        
        elif op == '3':
            # 3 - view discharged patients
            #ToDo4
            admin.view_discharged_patients(discharged_patients)

        elif op == '4':
            # 4- Assign doctor to a patient
            admin.assign_doctor_to_patient(patients, doctors)

        elif op == '5':
            # 5- Update admin detais
            admin.update_details()

        elif op == '6':
            admin.view_patient(patients)

        elif op == '7':
            admin.relocate_doctor(doctors,patients)

        elif op == '8':
            admin.same_family(patients)

        elif op == '9':
            admin.get_management_report(doctors,patients)

        elif op == '10':
            admin.read_patient_data("patients.txt")

        elif op == '11':
            admin.load_patients_data(patients,'patients.txt')   
            
        elif op == '12':
            # 6 - Quit
            #ToDo5
            print('Goodbye!')
            running = False                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  

        else:
            # the user did not enter an option that exists in the menu
            print('Invalid option. Try again')

if __name__ == '__main__':
    main()


          

