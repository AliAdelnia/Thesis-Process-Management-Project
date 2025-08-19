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

    def input_data(self, py_ID, title, chek, kye_word, year, season):
        def save_data(data):
            for d in data:
                if d["Un_ID"] == py_ID:
                    d["title"] = title
                    d["abstract"] = chek
                    d["kyewords"] = kye_word
                    d["year"] = year
                    d["season"] = season
                    d["status"] = "Archived"
                    print(f"information was recorded for this thesis{py_ID}")
            return data
        return self.file.updat_files(self.file.Dissertations, save_data)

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
        for stu in persons.get("Students", []):
            if stu["ID_daneshjo"] == stu_ID:
                return f"{stu['first_name']} {stu['last_name']}"
        return 'nom'

    def name_pro(self, pro_ID, persons):
        for pro in persons.get("Professors", []):
            if pro["ID_ostad"] == pro_ID:
                return f"{pro['first_name']} {pro['last_name']}"
        return 'nom'

    def Search_archive(self, title=None, pro_name=None, kyeword=None, nev_name=None, year=None):
        payannameh = self.file.read_as_file(self.file.Dissertations)
        persons = self.file.read_as_file(self.file.Persons_file)
        res = []

        for pya in payannameh:
            if pya.get("status") != "Archived":
                continue
            if year and pya.get("year") != year:
                continue
            if title and title.lower() not in pya["title"].lower():
                continue
            stu_name = self.name_stu(pya["ID_stu"], persons)
            if nev_name and nev_name.lower() not in stu_name.lower():
                continue
            if kyeword:
                kyw = [kew.lower() for kew in pya.get("kyewords", [])]
                if not any(kyeword.lower() in kew for kew in kyw):
                    continue

            os_mentor = self.name_pro(pya["mentor"], persons)
            internal_referee = self.name_pro(pya["internal_referee"], persons)
            foreign_referee = self.name_pro(pya["foreign_referee"], persons)
            if pro_name:
                name_pr = [os_mentor, internal_referee, foreign_referee]
                if not any(pro_name.lower() in pr.lower() for pr in name_pr if pr != "nom"):
                    continue

            sco = pya.get("score" , {}).get("final")
            result = {
                "title": pya["title"],
                "abstract": pya["abstract"],
                "text": pya.get("files", {}).get("pdf", "inval"),
                "kyewords": ",".join(pya.get("kyewords", [])),
                "author": stu_name,
                "year": pya["year"],
                "Half_year": pya.get("season", "nom"),
                "internal_referee": internal_referee,
                "foreign_referee": foreign_referee,
                "link_downlod": pya.get("files", {}).get("pdf", "inval"),
                "scor": f"{sco} ({self.evaluation(sco)})" if sco else "inval"
            }
            res.append(result)

        return res


if __name__ == "__main__":
    print("This file is run as the main program")
