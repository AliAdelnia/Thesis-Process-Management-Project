# فایل ثبت پایان نامه ها
from Files_module import files


class final_registration:
    def __init__(self):
        self.file = files()

    def input_pdf(self, py_ID, file_path):
        if not self.file.valid_pdf(file_path):
            print("file pdf invalid!")
            return False
        path_pd = self.file.save_files_uplod(
            file_path, f"{py_ID}_p)", [".pdf"])
        if not path_pd:
            return False

        def save_pd(data):
            for d in data:
                if d["Un_ID"] == py_ID:
                    if "files" not in d:
                        d["files"] = {}
                    d["files"]["pdf"] = path_pd
                    print(f"saved flies pdf by {py_ID}")
            return data
        return self.file.updat_files(self.file.Dissertations, save_pd)

    def input_img_jfa(self, py_ID, file_path):
        if not self.file.valid_img(file_path):
            print("file image invalid!")
            return False
        path_im = self.file.save_files_uplod(
            file_path, f"{py_ID}_ip", [".jpg"])
        if not path_im:
            return False

        def save_im(data):
            for d in data:
                if d["Un_ID"] == py_ID:
                    if "files" not in d:
                        d["files"] = {}
                    d["files"]["jel_fa"] = path_im
                    print(f"saved image jeld fa by {py_ID}")
            return data
        return self.file.updat_files(self.file.Dissertations, save_im)

    def input_img_jeng(self, py_ID, file_path):
        if not self.file.valid_img(file_path):
            print("file image invalid!")
            return False
        path_im = self.file.save_files_uplod(
            file_path, f"{py_ID}_ip", [".jpg"])
        if not path_im:
            return False

        def save_im(data):
            for d in data:
                if d["Un_ID"] == py_ID:
                    if "files" not in d:
                        d["files"] = {}
                    d["files"]["jel_en"] = path_im
                    print(f"saved image jeld en by {py_ID}")
            return data
        return self.file.updat_files(self.file.Dissertations, save_im)

    def input_data(self, py_ID, ID_stu, title, chek, kye_word, year, season):
        try:
            year = int(year)
            if year < 1300 or year > 1500:
                print("error")
                return False
        except ValueError:
            print("error")
            return False
        if not py_ID:
            print("error")
            return False
        if len(title) > 200:
            print("error")
            return False
        if len(chek) > 500:
            print("error")
            return False
        if not kye_word:
            print("error")
            return False
        if not season:
            print("error")
            return False
        requests = self.file.read_as_file(self.file.Requests)
        approved_request = next((r for r in requests if r["ID_stu"] == ID_stu and r["status"] == "Approved"), None)
        if not approved_request:
            print("error")
            return False
        data = self.file.read_as_file(self.file.Dissertations)
        if data is None:
            data = []
        if any(d["Un_ID"] == py_ID for d in data):
            print(f"payan nameh {py_ID} sabt shodeh !")
            return False
        persons = self.file.read_as_file(self.file.Persons_file)
        name_stu = next((f"{p['first_name']} {p['last_name']}" for p in persons.get("Students", []) if p["ID_daneshjo"] == ID_stu), None)
        name_pro = next((f"{p['first_name']} {p['last_name']}" for p in persons.get("Professors", []) if p["ID_ostad"] == approved_request["ID_ostad"]), None)
        if not name_stu or not name_pro:
            print("error")
            return False
        new_thesis = {
            "Un_ID": py_ID,
            "ID_stu": ID_stu,
            "advisor": approved_request["ID_ostad"],
            "name_stu": name_stu,
            "name_pro": name_pro,
            "title": title,
            "abstract": chek,
            "kyewords": kye_word,
            "year": year,
            "season": season,
            "status": "Registered"  
        }
        data.append(new_thesis)
        if self.file.write_at_file(self.file.Dissertations, data):
            print(f"informatio payan nameh {py_ID} sabt shod .")
            return True
        else:
            print("error")
            return False

    def evaluation(self, score):
        if 17 <= score <= 20:
            return "A"
        elif 13 <= score < 17:
            return "B"
        elif 10 <= score < 13:
            return "C"
        else:
            return "D"

    def name_stu(self, stu_ID, persons):
        return self.file.get_person_name(stu_ID, "student")

    def name_pro(self, pro_ID, persons):
       return self.file.get_person_name(pro_ID, "professor")
    
    def Search_archive(self, title=None, pro_name=None, kyeword=None, nev_name=None, year=None):
        payannameh = self.file.read_as_file(self.file.Dissertations)
        persons = self.file.read_as_file(self.file.Persons_file)
        res = []

        for pya in payannameh:
            archived = pya.get("status") == "Archived" or pya.get("evaluation", {}).get("status") == "Archived"
            if not archived:
                continue
            if year and str(pya.get("year")) != str(year):
                continue
            if title and title.lower() not in pya.get("title", "").lower():
                continue
            stu_name = self.name_stu(pya["ID_stu"], persons)
            if nev_name and nev_name.lower() not in stu_name.lower():
                continue
            if kyeword:
                kyw = [kew.lower() for kew in pya.get("kyewords", [])]
                if not any(kyeword.lower() in kew for kew in kyw):
                    continue
            advisor = self.name_pro(pya.get("advisor"), persons)
            internal_referee = self.name_pro(pya.get("defense", {}).get("internal_referee"), persons)
            foreign_referee = self.name_pro(pya.get("defense", {}).get("foreign_referee"), persons)
            if pro_name:
                name_pr = [advisor, internal_referee, foreign_referee]
                if not any(pro_name.lower() in pr.lower() for pr in name_pr if pr != "nom"):
                    continue
            sco = pya.get("scor", {}).get("final")
            result = {
                "title": pya["title"],
                "abstract": pya["abstract"],
                "text": pya.get("files", {}).get("pdf", "inval"),
                "kyewords": ",".join(pya.get("kyewords", [])),
                "author": stu_name,
                "year / Half_year": f"{pya['year']}/{pya.get('season', 'nom')}",
                "Judges": f"internal: {internal_referee}, foreigner: {foreign_referee}",
                "Supervisor": advisor,
                "link_downlod": pya.get("files", {}).get("pdf", "inval"),
                "scor": f"{sco} ({self.evaluation(sco)})" if sco else "inval"
            }
            res.append(result)
            
        return res
    
if __name__ == "__main__":
    print("This file is run as the main program")
