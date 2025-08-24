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
                if r["type_request"] == "defa":
                    title = r.get("title", "nom") 
                else:
                    lesson = next((l for l in self.file.read_as_file(self.file.Courses_offered)["Lessons"] if l["Un_ID"] == r.get("ID_lesson")), None)
                    title = lesson["Title"] if lesson else "nom"
                rez.append(r)
                print(f"ID: {r['Un_ID']} , daneshjo: {r['ID_stu']} , title: {title} , type: {r['type_request']} , status: {r['status']}")
        if not rez:
            print("request not found!")
        return rez
        
    def requesta_status(self , req_ID , re_stats = True):
        def requ_status(data):
            for re in data:
                if re["Un_ID"] == req_ID and re["ID_ostad"] == self.ID_ostad:
                    if re_stats:
                        if re["type_request"] == "Taking_lessons":
                            lessons = self.file.read_as_file(self.file.Courses_offered)["Lessons"]
                            lesson = next((l for l in lessons if l["Un_ID"] == re["ID_lesson"]), None)
                            if lesson and lesson["Capacity"] > 0:
                                lesson["Capacity"] -= 1
                                self.file.write_at_file(self.file.Courses_offered, {"Lessons": lessons})
                                re["status"] = "Approved"
                                re["date_o"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                                self.capacity(self.ID_ostad, role="advisor", temp=True)
                                print(f"request {req_ID} Approved!")
                            else:
                                print(f"Capacity of course is full or lesson not found! Cannot approve.")
                                return data
                        elif re["type_request"] == "defa":
                            all_requests = self.file.read_as_file(self.file.Requests)
                            approved_lesson = next(
                                (r for r in all_requests 
                                if r["ID_stu"] == re["ID_stu"] and r["ID_ostad"] == self.ID_ostad 
                                and r["type_request"] == "Taking_lessons" and r["status"] == "Approved"), 
                                None
                            )
                            if not approved_lesson:
                                print(f"No approved lesson request found for student {re['ID_stu']}! Cannot approve defense.")
                                return data
                            dissertations = self.file.read_as_file(self.file.Dissertations)
                            thesis = next((t for t in dissertations if t["ID_stu"] == re["ID_stu"] and t["advisor"] == self.ID_ostad), None)
                            if not thesis:
                                print(f"No thesis found for student {re['ID_stu']} with advisor {self.ID_ostad}!")
                                return data
                            thesis["defense_approved_date"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            self.file.write_at_file(self.file.Dissertations, dissertations)
                            re["status"] = "Approved"
                            re["date_o"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                            print(f"Defense request {req_ID} Approved!")
                        else:
                            print(f"Unknown request type: {re['type_request']}")
                            return data
                    else:
                        re["status"] = "Rejected"
                        re["date_o"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        print(f"request {req_ID} Rejected!")
                    return data
            print(f"Request {req_ID} not found or not assigned to this professor!")
            return data
        return self.file.updat_files(self.file.Requests, requ_status)

    def status_asnad(self , py_ID , approved = True):
        def madarek(data):
            thesis = next((m for m in data if m["Un_ID"] == py_ID and m["advisor"] == self.ID_ostad), None)
            if not thesis:
                print(f"payan nameh ba ID {py_ID} yaft nashod or nou yuo ostad rahnema in payan nameh!")
                return data
            texts = ["title", "abstract", "kyewords", "year", "season"]
            files_pj = ["pdf", "jel_fa", "jel_en"]
            has_data = any(t in thesis and thesis[t] for t in texts) or "files" in thesis
            if not has_data:
                print(f"not information for payan nameh {py_ID} sabt nashodeh!")
                return data
            defects = []
            for t in texts:
                if t not in thesis or not thesis[t]:
                    defects.append(t)
            for f in files_pj:
                if f not in thesis.get("files", {}):
                    defects.append(f)
            if defects:
                thesis["doc_status"] = f"documents Rejected -> defects: {','.join(defects)}"
                print(f"payan nameh {py_ID} rejected ! defects: {defects}")
                return data
            if approved:
                thesis["doc_status"] = "doc_Approved"
                print(f"asnad payan nameh {py_ID} approved.")
            else:
                thesis["doc_status"] = "doc_Rejected"
                print(f" asnad payan nameh {py_ID} reject.")
            return data
        return self.file.updat_files(self.file.Dissertations, madarek)

    def defense(self , py_ID , date , ID_d_internal , ID_d_foreign):
        def defa(data):
            for pyan in data:
                if pyan["Un_ID"] == py_ID and pyan["advisor"] == self.ID_ostad:
                    requests = self.file.read_as_file(self.file.Requests)
                    defense_request = next(
                        (r for r in requests 
                        if r["ID_stu"] == pyan["ID_stu"] and r["ID_ostad"] == self.ID_ostad 
                        and r["type_request"] == "defa" and r["status"] == "Approved"), 
                        None
                    )
                    if not defense_request:
                        print(f"No approved defense request found for thesis {py_ID} with student {pyan['ID_stu']}!")
                        return data
                    if not pyan.get("defense_approved_date"):
                        print(f"Defense approval date not set for thesis {py_ID}!")
                        return data
                    try:
                        datetime.datetime.strptime(pyan["defense_approved_date"], "%Y-%m-%d %H:%M:%S")
                    except ValueError:
                        print(f"Invalid defense approval date format for thesis {py_ID}!")
                        return data
                    if ID_d_internal == self.ID_ostad:
                        print("Internal referee cannot be the same as the advisor!")
                        return data
                    persons = self.file.read_as_file(self.file.Persons_file)
                    internal_cap = next((p['capacity_reviewer'] for p in persons["Professors"] if p["ID_ostad"] == ID_d_internal), 0)
                    foreign_cap = next((p['capacity_reviewer'] for p in persons["Professors"] if p["ID_ostad"] == ID_d_foreign), 0)
                    if internal_cap <= 0:
                        print(f"Internal referee {ID_d_internal} has no capacity!")
                        return data
                    if foreign_cap <= 0:
                        print(f"Foreign referee {ID_d_foreign} has no capacity!")
                        return data
                    self.capacity(ID_d_internal, role="reviewer", temp=True)
                    self.capacity(ID_d_foreign, role="reviewer", temp=True)
                    pyan["defense"] = {
                        "date": date,
                        "internal_referee": ID_d_internal,
                        "foreign_referee": ID_d_foreign,
                        "status": "start"
                    }
                    print(f"The defense session for the thesis {py_ID} has been registered!")
                    return data
            print(f"The thesis with ID {py_ID} was not found or you are not its supervisor!")
            return data
        return self.file.updat_files(self.file.Dissertations, defa)

    def score_registration(self , py_ID , in_scor , ot_scor):
        if not (0 <= in_scor <= 20 and 0 <= ot_scor <= 20):
            print("Scores must be between 0 and 20!")
            return False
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
                    d["status"] = "Archived"
                    self.capacity(self.ID_ostad , role="advisor" , temp=False)
                    if "defense" in d :
                        self.capacity(d["defense"]["internal_referee"] , role="reviewer" , temp=False)
                        self.capacity(d["defense"]["foreign_referee"] , role="reviewer" , temp=False)
                    print(f"payan nameh {py_ID} archived")
            return data
        return self.file.updat_files(self.file.Dissertations , result_defa)
    
    def stu_manage(self):
        requests = self.file.read_as_file(self.file.Requests)
        payan_nameh = self.file.read_as_file(self.file.Dissertations)
        person = self.file.read_as_file(self.file.Persons_file)
        my_stu = []

        def stu_name(ID_stu):
            for p in person.get("Students", []):
                if p["ID_daneshjo"] == ID_stu:
                    return f"{p['first_name']} {p['last_name']}"
            return "nom"
        for req in requests:
            if req.get("ID_ostad") == self.ID_ostad and req.get("status") == "Approved":
                ID_stu = req["ID_stu"]
                name_student = stu_name(ID_stu)
                py = next((p for p in payan_nameh if p.get("ID_stu") == ID_stu and p.get("advisor") == self.ID_ostad), None)
                title = py.get("title", "payan nameh sabt nashodeh") if py else "payan nameh sabt nashodeh"
                doc_status = py.get("doc_status", "nom") if py else "nom"
                defa_status = py.get("defense", {}).get("status", "nom") if py else "nom"
                information = {
                    "ID_stu": ID_stu,
                    "name_stu": name_student,
                    "title": title,
                    "doc_status": doc_status,
                    "defa_status": defa_status
                }
                if information not in my_stu: 
                    my_stu.append(information)

        if my_stu:
            print(f"list students ostad {self.ID_ostad}: ")
            for s in my_stu:
                print(f"{s['name_stu']} (ID:{s['ID_stu']}) ** payan_nameh:{s['title']} ** asnad:{s['doc_status']} ** defa_status:{s['defa_status']}")
        else:
            print("student yaft nashod!")
        return my_stu

    
if __name__ == "__main__":
    print("This file is run as the main program")