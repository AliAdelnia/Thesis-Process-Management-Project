#فایل کار های اساتید
from Files_module import files
import datetime

class professor:
    def __init__(self , ID_ostad):
        self.file = files()
        self.ID_ostad = ID_ostad

    def capacity(self , ID_ostad , role = "advisor" ,  temp = True ):
       def st_copaciy(data):
        for o in data["Professors"]:
            if o["ID_ostad"] == ID_ostad:
                if role == "advisor":
                    if temp and o['capacity_advisor'] > 0 :
                        o['capacity_advisor'] -= 1
                    elif not temp :
                        o['capacity_advisor'] +=1
                elif role == "reviewer":
                    if temp and o['capacity_reviewer'] > 0 :
                        o['capacity_reviewer'] -= 1
                    elif not temp :
                        o['capacity_reviewer'] +=1
        return data
       return self.file.updat_files(self.file.Persons_file , st_copaciy)

    def view_list_requests(self):
        request = self.file.read_as_file(self.file.Requests)
        rez = []
        for r in request:
            if r["ID_ostad"] == self.ID_ostad:
                rez.append(r)
                print(f"ID: {r['Un_ID']} , daneshjo: {r['ID_stu']} , title: {r['title']} , status: {r['status']}")
        if not rez:
            print("request not found!")
        return rez
        
    def requesta_status(self , req_ID , re_stats = True):
        def requ_status(data):
            for re in data:
                if re["Un_ID"] == req_ID and re["ID_ostad"] == self.ID_ostad:
                    if re_stats:
                        re["status"] = "Approved"
                        re["date_o"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        self.capacity(self.ID_ostad,role="advisor" , temp=True)
                        print(f"request {req_ID} Approved!")
                    else:
                        re["status"] = "Rejected"
                        re["date_o"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        print(f"request {req_ID} Rejected!")
            return data
        return self.file.updat_files(self.file.Requests, requ_status)
            
    def defense(self , py_ID , date , ID_d_internal , ID_d_foreign):
        def defa (data):
            for pyan in data:
                if pyan["Un_ID"] == py_ID and pyan["advisor"] == self.ID_ostad:
                    get_date = pyan.get("date_o")
                    if not get_date :
                        print("request not accepted!")
                        return data
                    date_t = datetime.datetime.strptime(get_date ,"%Y-%m-%d %H:%M:%S")
                    if (datetime.datetime.now() - date_t).days < 90 :
                        print("Three months have not passed since the request!")
                        return data
                    self.capacity(ID_d_internal , role="reviewer" , temp=True)
                    self.capacity(ID_d_foreign , role="reviewer" , temp=True)
                    pyan["defense"] = {"date" : date , "internal_referee":ID_d_internal , "foreign_referee":ID_d_foreign , "status":"start"}
                    print(f"jalaseh defa baray payan nameh {py_ID} sabt shod!")
            return data
        return self.file.updat_files(self.file.Dissertations , defa)

    def score_registration(self , py_ID , in_scor , ot_scor):
        def scor (data):
            for s in data:
                if s["Un_ID"] == py_ID and s["advisor"] == self.ID_ostad:
                    final_scor = (in_scor + ot_scor) / 2
                    s["scor"] = {"internal_referee" : in_scor , "foreign_referee" : ot_scor , "final" :final_scor}
                    print(f"scor payan nameh {py_ID} sabt shod!")
            return data
        return self.file.updat_files(self.file.Dissertations , scor)

    def evaluation_j_defa(self , py_ID , attendees , result = "pass"):
        person = self.file.read_as_file(self.file.Persons_file)
        def name_pro(ID):
            for p in person["Professors"]:
                if p["ID_ostad"] == ID :
                    return f"{p['first_name']} {p['last_name']}"
            return ID
        def result_defa(data):
            for d in data:
                if d["Un_ID"] == py_ID and d["advisor"] == self.ID_ostad:
                    advisor = d.get("advisor")
                    internal = d.get("defense", {}).get("internal_referee")
                    foreign = d.get("defense", {}).get("foreign_referee")
                    d["evaluation"] = {"advisor":name_pro(advisor) , "internal_referee":name_pro(internal) , "foreign_referee":name_pro(foreign) , "attendees" : attendees , "result":result , "status" : "Archived"}
                    self.capacity(self.ID_ostad , role="advisor" , temp=False)
                    if "defense" in d :
                        self.capacity(d["defense"]["internal_referee"] , role="reviewer" , temp=False)
                        self.capacity(d["defense"]["foreign_referee"] , role="reviewer" , temp=False)
                    print(f"payan nameh {py_ID} archived")
            return data
        return self.file.updat_files(self.file.Dissertations , result_defa)
    
if __name__ == "__main__":
    print("This file is run as the main program")