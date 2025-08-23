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

    def status_asnad(self , py_ID , approved = True):
        def madarek(data):
            for m in data:
                if m["Un_ID"] == py_ID and m["advisor"] == self.ID_ostad:
                    texts = ["title", "abstract", "kyewords", "year", "season"]
                    files_pj = ["pdf", "jel_fa", "jel_en"]
                    defects = []
                    for t in texts:
                        if t not in m or not m[t]:
                            defects.append(t)
                    for f in files_pj:
                        if f not in m.get("files" , {}):
                            defects.append(f)
                    if defects:
                        m["doc_status"] = f"documents Rejected -> defects : {','.join(defects)} "
                        print(f"payan nameh {py_ID} Rejected! defects: {defects} ")
                        return data
                    if approved:
                        m["doc_status"] = "doc_Approved"
                        print(f"asnad payan nameh {py_ID} approved shod.")
                    else:
                        m["doc_status"] = "doc_Rejected"
                        print(f"asnad payan nameh {py_ID} Rejected shod.")
            return data
        return self.file.updat_files(self.file.Dissertations , madarek)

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
                    d["evaluation"] = {"advisor":name_pro(advisor) , "internal_referee":name_pro(internal) , "foreign_referee":name_pro(foreign) , "attendees" : attendees or [] , "result":result , "status" : "Archived"}
                    self.capacity(self.ID_ostad , role="advisor" , temp=False)
                    if "defense" in d :
                        self.capacity(d["defense"]["internal_referee"] , role="reviewer" , temp=False)
                        self.capacity(d["defense"]["foreign_referee"] , role="reviewer" , temp=False)
                    print(f"payan nameh {py_ID} archived")
            return data
        return self.file.updat_files(self.file.Dissertations , result_defa)
    
    def stu_manage(self):
        payan_nameh = self.file.read_as_file(self.file.Dissertations)
        person = self.file.read_as_file(self.file.Persons_file)
        my_stu=[]

        def stu_name(ID_stu):
            for p in person.get("Students" , []):
                if p["ID_daneshjo"] == ID_stu :
                    return f"{p['first_name']} {p['last_name']}"
                return "nom"
            
        for py in payan_nameh:
            if py.get("advisor") == self.ID_ostad:
                name_student = stu_name(py["ID_stu"])
                title = py.get("title" , "nom")
                doc_status = py.get("doc_status" , "waiting...")
                defa_status = py.get("defense", {}).get("status","nom")
                information={"ID_stu":py["ID_stu"] , "name_stu":stu_name , "title":title,"doc_status":doc_status,"defa_status":defa_status}
                my_stu.append(information)
        if my_stu:
            print(f"list daneshjoyan ostad {self.ID_ostad}: ")
            for s in my_stu:
                print(f"{s['name_stu']} (ID:{s['ID_stu']}) ** payan nameh:{s['title']} ** asnad:{s['doc_status']} ** status def:{s['defa_status']}")
        else:
            print("daneshjoee yaft nashod!")
        return my_stu
    
if __name__ == "__main__":
    print("This file is run as the main program")