#فایل کار های دانشجویان
from Files_module import files
import datetime

class daneshjo:
    def __init__(self , ID_stu):
        self.ID_stu = ID_stu
        self.file = files()

    def requests(self , ID_lesson):
        reqs = self.file.read_as_file(self.file.Requests)
        UID_req = f'Number_{len(reqs)+1}'
        find_les = self.file.read_as_file(self.file.Courses_offered)["Lessons"]
        lesson = next((l for l in find_les if l["Un_ID"] == ID_lesson) , None)
        if not lesson:
            return "lesson invalid!"
        
        request_receive = { "Un_ID":UID_req , "ID_stu":self.ID_stu , "ID_lesson":ID_lesson ,"ID_ostad":lesson["ID_ostad"] ,"type_request":"Taking_lessons" ,"status":"waiting..." , "date":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        return self.file.add_requ(request_receive)


    def view_satus(self):
        all_requests = self.file.read_as_file(self.file.Requests)
        req = [x for x in all_requests if x["ID_stu"] == self.ID_stu]
        return req

    def request_again(self ,ID_lesson):
       r = self.file.read_as_file(self.file.Requests)
       b_r = None
       for req in r:
           if req["ID_stu"] == self.ID_stu and req["Un_ID"] == ID_lesson and req["status"] == "Rejected":
               b_r = req
               break
       if not b_r:
           return "request not found!"
       
       ID_lesson = b_r["ID_lesson"]
       find_les = self.file.read_as_file(self.file.Courses_offered)["Lessons"]
       les = next((l for l in find_les if l["Un_ID"] == ID_lesson) , None)
       if not les:
            return "lesson invalid!"
       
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
            return f"EROOR: request get yaft nashod!"
        if req_get ["status"] != "Approved" :
            return f"The application has not yet been approved!"
        date_r = datetime.datetime.strptime(req_get["date_o"] ,"%Y-%m-%d %H:%M:%S")
        if (datetime.datetime.now() - date_r).days < 90 :
            return f"Try again after three months, no later than three months after the request!"
        
        def req_defa(da):
            for i in da:
                if i["Un_ID"] == ID_lesson and i["ID_stu"] == self.ID_stu:
                    i["type_request"] = "defa"
                    i["request_defa"] ={"title":title , "date_reqest":date ,"status":"waiting..." }
                    i["ID_ostad"] = req_get["ID_ostad"]
            return da
        return self.file.updat_files(self.file.Requests , req_defa)
  
if __name__ == "__main__":
    print("This file is run as the main program")