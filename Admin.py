from Doctor import Doctor
from Patient import Patient

class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__address =  address

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')

    def login(self) :
        """
        A method that deals with the login
        Raises:
            Exception: returned when the username and the password ...
                    ... don`t match the data registered
        Returns:
            string: the username
        """
    
        print("-----Login-----")
        #Get the details of the admin

        username = input('Enter the username: ')
        password = input('Enter the password: ')

        # check if the username and password match the registered ones
        #ToDo1
        try:
            with open('admin.txt', 'r') as file:
                data = file.readlines()
                if username == data[0].strip() and password == data[1].strip():
                    return True
                else:
                    return False
        except FileNotFoundError:
            print('The file was not found.')
            return False

    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return True

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        """
        Get the details needed to add a doctor
        Returns:
            first name, surname and ...
                            ... the speciality of the doctor in that order.
        """
        #ToDo2
        first_name = input('Enter the first name: ')
        surname = input('Enter the surname: ')
        speciality = input('Enter the speciality: ')
        return first_name, surname, speciality
    

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        #ToDo3
        op = input('Option: ').lower()  # make the user input lowercase
        try:
           

        # register
            if op == '1':
                print("-----Register-----")

                # get the doctor details
                print('Enter the doctor\'s details:')
                #ToDo4
                first_name, surname, speciality = self.get_doctor_details(doctors)

                # check if the name is already registered
                name_exists = False
                for doctor in doctors:
                    if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                        print('Name already exists.')
                        #ToDo5
                         # save time and end the loop

                #ToDo6
                doctors.append(Doctor(first_name, surname, speciality)) # add the doctor ...
                                                            # ... to the list of doctors
                print('Doctor registered.')

            # View
            elif op == '2':
                print("-----List of Doctors-----")
                #ToDo7
                print('ID |          Full Name           |  Speciality')
                self.view(doctors)

            # Update
            elif op == '3':
                while True:
                    print("-----Update Doctor`s Details-----")
                    print('ID |          Full name           |  Speciality')
                    self.view(doctors)
                    try:
                        index = int(input('Enter the ID of the doctor: ')) - 1
                        doctor_index=self.find_index(index,doctors)
                        if doctor_index!=False:
                    
                            break
                            
                        else:
                            print("Doctor not found")

                        
                            # doctor_index is the ID mines one (-1)
                            

                    except ValueError: # the entered id could not be changed into an int
                        print('The ID entered is incorrect')

                # menu
                print('Choose the field to be updated:')
                print(' 1 First name')
                print(' 2 Surname')
                print(' 3 Speciality')
                op = int(input('Input: ')) # make the user input lowercase

                #ToDo8
                # update the first name
                if op == 1:
                    first_name = input('Enter the new first name: ')
                    doctors[index].set_first_name(first_name)
                    print('The first name has been updated.')

                # update the surname
                elif op == 2:
                    surname = input('Enter the new surname: ')
                    doctors[index].set_last_name(surname)
                    print('The surname has been updated.')

                # update the speciality
                elif op == 3:
                    speciality = input('Enter the new speciality: ')
                    doctors[index].set_speciality(speciality)
                    print('The speciality has been updated.')

               

                

            # Delete
            elif op == '4':
                print("-----Delete Doctor-----")
                print('ID |          Full Name           |  Speciality')
                self.view(doctors)

                doctor_index = input('Enter the ID of the doctor to be deleted: ')
                #ToDo9
                try:
                    doctor_index = int(doctor_index) - 1
                    if self.find_index(doctor_index,doctors)!=False:
                        del doctors[doctor_index]
                        print('Doctor deleted.')
                    else:
                        print('The id entered is incorrect')

                except ValueError:
                    print('The id entered is incorrect')

            
                
            # if the id is not in the list of patients
            else:
                print('Invalid operation choosen. Check your spelling!')
        except ValueError:
            print('Invalid operation choosen. Check your spelling!')

    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |         Symptoms')
        #ToDo10
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |     Symptoms')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')
            return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms() # print the patient symptoms

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctors)!=False:
                    
                # link the patients to the doctor and vice versa
                #ToDo11
                patients[patient_index].link(doctors[doctor_index].full_name())
                doctors[doctor_index].add_patient(patients[patient_index].full_name())
                print(patients[patient_index].get_doctor())
                print('The patient is now assign to the doctor.')

                
                

            # if the id is not in the list of doctors
            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')


    def discharge_patients(self, patients, discharge_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
        print("-----Discharge Patient-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |      Symptoms')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        #ToDo12
        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures
            
            # link the patients to the doctor and vice versa
            #ToDo11
            else:
                patient_index  in range(len(patients))
                discharge_patients.append(patients.pop(patient_index))
                print('The patient has been discharged.')
            

            # discharge_patients.append(patients[patient_index])
            # del patients[patient_index]
            # print('The patient has been discharged.')

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')


    def view_discharged_patients(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |      Symptoms')
        #ToDo13
        self.view(discharged_patients)

    def update_details(self):
        """
        Allows the user to update and change username, password and address
        """

        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        
        
        try:
            op = int(input('Input: '))
            if op == 1:
                new_username = input('Enter the new username: ')
                with open('admin.txt', 'r') as file:
                    data = file.readlines()
                    data[0] = new_username + '\n'

                with open('admin.txt', 'w') as file:
                    file.writelines(data)   

                print('The username has been updated.')

            elif op == 2:
                new_password = input('Enter the new password: ')
                with open('admin.txt', 'r') as file:
                    data = file.readlines()
                    data[1] = new_password + '\n'

                with open('admin.txt', 'w') as file:
                    file.writelines(data)
                print('The password has been updated.')
          
        except ValueError:
            print('Invalid operation choosen. Check your spelling!')

        

    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |    Symptoms')
        #ToDo10
        self.view(patients)


    def relocate_doctor(self,doctor,patients):
        """
        Relocate the doctor to a new address
        Args:
            doctor (Doctor): the doctor to be relocated
        """
       

        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode  |      Symptoms')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
                    print('The id entered is incorrect')
                    return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctor)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctor)!=False:
                    
                # link the patients to the doctor and vice versa
                #ToDo11
                patients[patient_index].link(doctor[doctor_index].full_name())
                doctor[doctor_index].add_patient(patients[patient_index].full_name())
                print(patients[patient_index].get_doctor())
                print('The patient is now relocate to the doctor.')
            # if the id is not in the list of doctors
            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')

    def same_family(self,patients):
        """
        Find patients with the same surname
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----Patients with the same surname-----")
        surname = input('Enter the surname: ')
        Family = []
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode |     Symptoms')
        #ToDo17
        for patient in patients:
            if patient.get_last_name() == surname:
                Family.append(patient)
        self.view(Family)

    def load_patients_data(self,patients, file):
        """
        Save the patients data to a file
        Args:
            patients (list<Patients>): list of all the active patients
        """
        with open(file, 'w') as f:
            for patient in patients:
                f.write(f'{patient.get_first_name()},{patient.get_last_name()},{patient.get_doctor()},{patient.get_age()},{patient.get_mobile()},{patient.get_postcode()},{patient.get_symptoms()}\n')
            print('The data has been saved.')
    
    def read_patient_data(self,file):
        """
        Read the patients data from a file
        Returns:
            list: list of all the active patients
        """
        patients = []
        try:
            with open(file, 'r') as f:
                print( f.read())
                # for line in data:
                #     line = line.strip().split(",")
                #     patients.append(Patient(line[0], line[1], line[2], line[3], line[4]))

        except FileNotFoundError:
            print('The file was not found.')
        return patients
    
    def get_management_report(self,doctors,patients):
        print("-----Management Report-----") 
        print('Choose the operation:')
        print('1 - Total number of doctors ')
        print('2 - Total number of patients per doctor')
        print('3 - Total number of appointments per doctor')
        print('4 - Total number of patients based on symptoms')

        op = input('Option: ')

        if op == '1':
            print(f'Total number of doctors: {len(doctors)}')

        elif op == '2':
            print('ID |          Full Name           |  Number of Patients')
            for index, doctor in enumerate(doctors):
                print(f'{index+1:3}|{doctor.full_name():^30}|{len(doctor.get_patients()):^20}')

        elif op == '3':
            print('ID |          Full Name           |  Number of Appointments')
            for index, doctor in enumerate(doctors):
                print(f'{index+1:3}|{doctor.full_name():^30}|{len(doctor.get_appointments()):^20}')

        elif op == '4':
                symptoms = []
                for patient in patients:
                    symptoms.append(patient.get_symptoms())
                print('       Symptoms     |   Number of Patients')
                for symptom in set(symptoms):
                    print(f'{symptom:^20}|{symptoms.count(symptom):^20}')
        else:
            print('Invalid operation choosen. Check your spelling!')


                        
                        

     