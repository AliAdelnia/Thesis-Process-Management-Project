#فایل دریافت اطلاعات 
import json
import os
import shutil
import datetime
import PyPDF2
from PIL import Image

class files:
    def __init__(self , data = 'data' , uplode = 'uplode' ):
        self.data = data
        self.uplode = uplode
        self.Persons_file = os.path.join(data , "Persons.json")
        self.Courses_offered = os.path.join(data , "Courses_offered.json")
        self.Dissertations = os.path.join(data , "Dissertations.json")
        self.Requests = os.path.join(data , "Requests.json")
        os.makedirs(data , exist_ok=True)
        os.makedirs(uplode, exist_ok=True)
        self.Create_file()
        self.Primary_data()

    def Create_file(self):
        creat = {self.Persons_file:{"Students" : [] , "Professors" : []},
                 self.Courses_offered : {"Lessons":[]},
                 self.Dissertations : [],
                 self.Requests: []}
        for file_path , creats in creat.items():
            if not os.path.exists(file_path):
                self.write_at_file(file_path , creats)

    def Primary_data(self):
        data_pri = {"Students":[{"Un_ID":"1" , "first_name": "ali" , "last_name":"ahmadi" , "ID_daneshjo":"12345" , "user_name":"aliahm" , "password":"123456789"},
                                 {"Un_ID":"2" , "first_name": "mamad" , "last_name":"mamadi" , "ID_daneshjo":"67891" , "user_name":"mmam" , "password":"987654321"},
                                 {"Un_ID":"3" , "first_name": "sara" , "last_name":"amiri" , "ID_daneshjo":"14785" , "user_name":"saramir" , "password":"147852369"}],

                    "Professors":[{"Un_ID":"1" , "first_name":"ali" , "last_name":"mamadi" , "ID_ostad":"1425" , "user_name":"ama" , "password":"147852369" , "capacity_advisor": 5, "capacity_reviewer": 10 },
                                   {"Un_ID":"2" , "first_name":"hasan" , "last_name":"hasani" , "ID_ostad":"2536" , "user_name":"hhsh" , "password":"987654320" , "capacity_advisor": 5, "capacity_reviewer": 10 },
                                   {"Un_ID":"3" , "first_name":"reza" , "last_name":"seydi" , "ID_ostad":"4758" , "user_name":"rszr" , "password":"258963147" , "capacity_advisor": 5, "capacity_reviewer": 10 },
                                   {"Un_ID":"4" , "first_name":"mina" , "last_name":"rezaey" , "ID_ostad":"6985" , "user_name":"minrez" , "password":"014785236" , "capacity_advisor": 5, "capacity_reviewer": 10 }]}
        ad_data = self.read_as_file(self.Persons_file)
        if not ad_data.get("Students") and not ad_data.get("Professors"):
            self.write_at_file(self.Persons_file , data_pri)
        data_pir_leson = {"Lessons":[{"Un_ID":"101" , "Title":"Artificial_intelligence_algorithms" , "Ostad":"mamadi" ,"ID_ostad": "1425" , "Year":1404 , "Half_year":"first" , "Capacity":5 , "reference":["book"] , "Number_of_sessions":9 , "Unit":6},
                                     {"Un_ID":"102" , "Title":"Systems_management" , "Ostad":"hasani" ,"ID_ostad":"2536" , "Year":1404 , "Half_year":"second" , "Capacity":7 , "reference":["book"] , "Number_of_sessions":8 , "Unit":5},
                                     {"Un_ID":"103" , "Title":"Computer_networks_and_security" , "Ostad":"seydi" , "ID_ostad":"4758" , "Year":1404 , "Half_year":"second" , "Capacity":8 , "reference":["book"] , "Number_of_sessions":10 , "Unit":8},
                                     {"Un_ID":"104" , "Title":"Software_engineering" , "Ostad":"rezaey" , "ID_ostad":"6985" , "Year":1404 , "Half_year":"first" , "Capacity":6 , "reference":["book"] , "Number_of_sessions":7 , "Unit":4}]}
        ad_les = self.read_as_file(self.Courses_offered)
        if not ad_les.get("Lessons"):
            self.write_at_file(self.Courses_offered , data_pir_leson)
        

    def read_as_file(self , file_path ):
        try:
            if os.path.exists(file_path):
                with open(file_path , "r" , encoding="utf-8") as f :
                    return json.load(f)
                return {}
        except json.JSONDecodeError:
            print(f"Error read file{file_path}")
            return {}
        except Exception as e:
            print(f"error: {str(e)}")
            return {}
        
    def write_at_file(self , file_path , dadeh):
        try:
            with open(file_path , "w" , encoding="utf-8") as f :
                json.dump(dadeh , f , ensure_ascii=False , indent= 4)
                return True
        except Exception as e:
            print(f"Error write file{file_path}: {str(e)}")
            return False
        
    def updat_files(self , file_path , updat_func):
        data = self.read_as_file(file_path)
        if data is not None:
            updat_data = updat_func(data)
            return self.write_at_file(file_path , updat_data) 
        return False
    
    def save_files_uplod(self , file_path , folder_name  , allowed_extensions = [".pdf",".jpg"]):
        try:
            if not os.path.exists(file_path):
                print(f"File {file_path} does not exist!")
                return None
            if os.path.getsize(file_path) > 10 * 1024 * 1024: 
                print("File size exceeds 10MB!")
                return None
            ext = os.path.splitext(file_path)[1].lower()
            if ext not in allowed_extensions:
                print(f"Format {ext} not allowed. Only {allowed_extensions} are permitted.")
                return None
            os.makedirs(self.uplode, exist_ok=True)
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            new_file_name = f"{timestamp}-{folder_name}{ext}"
            destination_path = os.path.join(self.uplode, new_file_name)
            if os.path.exists(destination_path):
                print(f"Destination file {destination_path} already exists!")
                return None
            shutil.copy(file_path, destination_path)
            return destination_path
        except Exception as e:
            print(f"Error: {e}")
            return None
       
    def valid_pdf(self , file_path):
        try:
            with open(file_path , "rb" ) as f:
                PyPDF2.PdfReader(f)
                return True
        except Exception:
            print("invalid file pdf")
            return False
    
    def valid_img(self , file_path):
        try:
            Image.open(file_path).verify()
            return True
        except Exception:
            print("invalid file image")
            return False
        
    def add_payan_nameh(self , data_pay):
        def creat_payan_nameh(data):
            if any(p["Un_ID"] == data_pay['Un_ID'] for p in data):
                print(f"in payan nameh ba in Id {data_pay['Un_ID']} vojod dareh!")
                return data
            data.append(data_pay)
            return data
        return self.updat_files(self.Dissertations ,creat_payan_nameh)
    
    def add_defa_j(self , ID_pay , data_dif):
        def creat_payan_nameh_dif(data):
            for dif in data:
                if dif["Un_ID"] == ID_pay:
                    dif["defa"] = data_dif
                    return data
                print(f"payan nameh ba in ID {ID_pay} yaft nashod!")
                return data
            return self.updat_files(self.Dissertations , creat_payan_nameh_dif)
        
    def add_requ(self , req_data):
        def creat_req(data):
            if any(r["Un_ID"] == req_data["Un_ID"] for r in data):
                print(f"in darkhast ba in Id {req_data['Un_ID']} vojod darad!")
                return data
            data.append(req_data)
            return data
        return self.updat_files(self.Requests , creat_req)
    def get_person_name(self, ID, role):
        data = self.read_as_file(self.Persons_file)
        if role == "student":
            for person in data.get("Students", []):
                if person["ID_daneshjo"] == ID:
                    return f"{person['first_name']} {person['last_name']}"
        elif role == "professor":
            for person in data.get("Professors", []):
                if person["ID_ostad"] == ID:
                    return f"{person['first_name']} {person['last_name']}"
        return "nom"

if __name__ == "__main__":
    print("This file is run as the main program")