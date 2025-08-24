#فایل کار های دانشجویان
from Files_module import files
import datetime

class daneshjo:
    def __init__(self , ID_stu):
        self.ID_stu = ID_stu
        self.file = files()

    def requests(self , ID_lesson):
        reqs = self.file.read_as_file(self.file.Requests)
        if any(r["ID_stu"] == self.ID_stu and r["status"] == "Approved" for r in reqs):
            print("You already have an approved course request! Cannot request another course.")
            return False
        find_les = self.file.read_as_file(self.file.Courses_offered)["Lessons"]
        lesson = next((l for l in find_les if l["Un_ID"] == ID_lesson) , None)
        if not lesson:
            return False
        if lesson["Capacity"] <= 0:
            print("Capacity of the course is full!")
            return False
        UID_req = f'Number_{len(reqs)+1}'
        request_receive = { "Un_ID":UID_req , "ID_stu":self.ID_stu , "ID_lesson":ID_lesson ,"ID_ostad":lesson["ID_ostad"] ,"type_request":"Taking_lessons" ,"status":"waiting..." , "date":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        return self.file.add_requ(request_receive)


    def view_satus(self):
        all_requests = self.file.read_as_file(self.file.Requests)
        req = [x for x in all_requests if x["ID_stu"] == self.ID_stu]
        return req

    def request_again(self ,ID_lesson):
       r = self.file.read_as_file(self.file.Requests)
       if any(req["ID_stu"] == self.ID_stu and req["status"] == "Approved" for req in r):
            print("You already have an approved course request! Cannot request another course.")
            return False
       b_r = None
       for req in r:
           if req["ID_stu"] == self.ID_stu and req["Un_ID"] == ID_lesson and req["status"] == "Rejected":
               b_r = req
               break
       if not b_r:
           return False
       
       ID_lesson = b_r["ID_lesson"]
       find_les = self.file.read_as_file(self.file.Courses_offered)["Lessons"]
       les = next((l for l in find_les if l["Un_ID"] == ID_lesson) , None)
       if not les:
            return False
       
       UID_req = f'Number_{len(r)+1}'
       n_request = { "Un_ID":UID_req , "ID_stu":self.ID_stu , "ID_lesson":ID_lesson ,"ID_ostad":les["ID_ostad"] ,"type_request":"Taking_lessons" ,"status":"waiting..." , "date":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}    
       return self.file.add_requ(n_request)
    

    def request_defense(self , ID_lesson , date , title):
        all_requests = self.file.read_as_file(self.file.Requests)

        req_get = None
        for re in all_requests :
            if re["ID_stu"] == self.ID_stu and re["Un_ID"] == ID_lesson:
                req_get = re
                break
        if not req_get :
            return False
        if req_get ["status"] != "Approved" :
            return False
        try:
          date_r = datetime.datetime.strptime(req_get["date_o"] ,"%Y-%m-%d %H:%M:%S")
        except ValueError:
            return False 
        if (datetime.datetime.now() - date_r).days < 90 :
            print("Three months have not passed since the request approval!")
            return False
        
        UID_req = f'Number_{len(all_requests)+1}'
        defense_request = {
            "Un_ID": UID_req,
            "ID_stu": self.ID_stu,
            "ID_lesson": ID_lesson,
            "ID_ostad": req_get["ID_ostad"],
            "type_request": "defa",
            "title": title,
            "date_reqest": date,
            "status": "waiting...",
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        if self.file.add_requ(defense_request):
            print("Defense request submitted as new request!")
            return True
        else:
            print("Failed to submit defense request!")
            return False
  
if __name__ == "__main__":
    print("This file is run as the main program")