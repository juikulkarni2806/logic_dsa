import time
import datetime
import threading

class Docter:
    def __init__(self,docid,name,spe,fee):
        self.docid=docid
        self.name=name
        self.spe=spe
        self.fee=fee

    def display_docter(self):
        print("Docter ID:",self.docid)
        print("Docter Name:",self.name)
        print("Docter's Specializetion:",self.spe)
        print("Docter's Fee:",self.fee)

class Patient:
    def __init__(self,pid,name,age,disease):
        self.pid=pid
        self.name=name
        self.__age=age
        self.disease=disease

    def display(self):
        print("Patient ID:",self.pid)
        print("Patient Name:",self.name)
        print("Patient Age:",self.__age)
        print("Patient's Disease:",self.disease)



    def get_age(self):
        return self.__age
    
    def set_age(self,age):
        if age<=0:
            raise ValueError("Age Must be Greater Than Zero.")

        else:
            return self.__age

    def billing(self,name,cfee):
        self.name=name
        self.cfee=cfee
        discount=(self.cfee*10)/100
        dfee=self.cfee-discount

        if self.cfee>5000:
            return dfee
        else:
            discount=0

        self.dfee = self.cfee - discount
         
        return self.dfee

    def display_bill(self):
        print("Counsultetion Fee:",self.cfee)
        print("Discounted Fee:",self.dfee)

class Hospital:
    def __init__(self,hos_name):
        self.hos_name=hos_name
        self.patients=[]

    def add_patients(self,patient):
        self.patients.append(patient)

    def dispaly_patients(self):
        for patient in self.patients:
            patient.display()


