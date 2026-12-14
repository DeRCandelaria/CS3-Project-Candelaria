# Parent Class
class Patient:
    def __init__(self, name, bill_amount, patient_type="Regular Patient"):
        self.__name = name
        self.__bill_amount = bill_amount
        self.__patient_type = patient_type

    # Get
    def get_name(self):
        return self.__name

    def get_bill_amount(self):
        return self.__bill_amount

    def get_patient_type(self):
        return self.__patient_type

    def get_final_bill(self):
        return self.__bill_amount

    # Set
    def set_name(self, name):
        self.__name = name

    def set_bill_amount(self, bill_amount):
        self.__bill_amount = bill_amount

    # Display
    def display_info(self):
        print("Patient Name:", self.__name)
        print("Patient Type:", self.__patient_type)
        print("Original Bill:", self.__bill_amount)
        print("Final Bill:", self.get_final_bill())


# Subclass 1:
class SeniorPatient(Patient):
    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount, patient_type="Senior Citizen")

    def get_final_bill(self):
        return self.get_bill_amount() * 0.80


# Subclass 2:
class PhilHealthPatient(Patient):
    def __init__(self, name, bill_amount):
        super().__init__(name, bill_amount, patient_type="PhilHealth Patient")

    def get_final_bill(self):
        return self.get_bill_amount() * 0.85


# Examples
print("Health Billing System")
print("---------------------")

patient1 = Patient("Juan Dela Cruz", 69000)
patient1.display_info()

print()

senior_patient1 = SeniorPatient("Maria Santos", 89000)
senior_patient1.display_info()

print()

philhealth_patient1 = PhilHealthPatient("Pedro Reyes", 15000)
philhealth_patient1.display_info()