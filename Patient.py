from Person import Person
class Patient(Person):
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, postcode,symptoms):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            address (string): address
        """

        #ToDo1
        super().__init__(first_name, surname)


        # self.__first_name = first_name
        # self.__surname = surname    
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__symptoms = symptoms
        self.__doctor = 'None'
        
       

    
    # def full_name(self) :
    #     """full name is first_name and surname"""
    #     #ToDo2
    #     self.__full_name = self.__first_name + ' ' + self.__surname
    #     return self.__full_name
    
    # def get_first_name(self):
    #     #ToDo3
    #     return self.__first_name
    
    # def get_surname(self):
    #     #ToDo4
    #     return self.__surname
    
    def get_age(self):  
        #ToDo5
        return self.__age
    
    def get_mobile(self):
        #ToDo6
        return self.__mobile
    
    def get_postcode(self):         
        #ToDo7
        return self.__postcode


    def get_doctor(self):
        #ToDo3
        return self.__doctor

    def link(self, doctor):
        """Args: doctor(string): the doctor full name"""
        self.__doctor = doctor

    def print_symptoms(self):
        """prints all the symptoms"""
        #ToDo4
        print(self.__symptoms)

    def set_new_symptoms(self, symptoms):
        """Args: symptoms(string): the symptoms"""
        #ToDo5
        self.__symptoms = symptoms

    def get_symptoms(self):
        """returns the symptoms"""
        #ToDo6
        return self.__symptoms

    def __str__(self):
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}|{self.__symptoms:^20}'
