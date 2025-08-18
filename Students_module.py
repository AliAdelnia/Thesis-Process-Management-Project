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
        request_receive = { "Un_ID":UID_req , "ID_stu":self.ID_stu , "ID_lesson":ID_lesson , "type_request":"Taking_lessons" ,"status":"waiting..." , "date":datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
        return self.file.add_requ(request_receive)


    def view_satus(self):
        all_requests = self.file.read_as_file(self.file.Requests)
        req = [x for x in all_requests if x["ID_stu"] == self.ID_stu]
        return req

    def request_again(self ,ID_lesson):
        def send_req(d):
            for re in d:
                if re["Un_ID"] == ID_lesson and re["ID_stu"] == self.ID_stu:
                    if re["status"] == "Rejected":
                        re["status"] = "waiting..."
                        re["date"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            return d 
        return self.file.updat_files(self.file.Requests , send_req)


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
        date_r = datetime.datetime.strptime(req_get["date"] ,"%Y-%m-%d %H:%M:%S")
        if (datetime.datetime.now() - date_r).days < 90 :
            return f"Try again after three months, no later than three months after the request!"
        
        def req_defa(da):
            for i in da:
                if i["Un_ID"] == ID_lesson and i["ID_stu"] == self.ID_stu:
                    i["type_request"] = "defa"
                    i["request_defa"] ={"title":title , "date_reqest":date ,"status":"waiting..." }
            return da
        return self.file.updat_files(self.file.Requests , req_defa)
  
if __name__ == "__main__":
    print("This file is run as the main program")