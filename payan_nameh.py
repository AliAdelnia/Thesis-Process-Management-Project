#فایل اصلی
import os
from colorama import Fore, Style, init
import Files_module as f
import Login_module as log
import Professors_module as pr
import Students_module as st
import Thesis_registration_module as trm
import datetime


init()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def welcom():
    clear_screen()
    print(Fore.CYAN + "*******************************************" + Style.RESET_ALL)
    print(Fore.YELLOW + "===========================================" + Style.RESET_ALL)
    print(Fore.MAGENTA + "Welcome to the virtual university system!" + Style.RESET_ALL)
    print(Fore.YELLOW + "===========================================" + Style.RESET_ALL)
    print(Fore.CYAN + "*******************************************" + Style.RESET_ALL)
    print()

def hom_page():
    print(Fore.BLUE + "Home:" + Style.RESET_ALL)
    print(Fore.CYAN + "1)login the system" + Style.RESET_ALL)
    print(Fore.CYAN + "2)exit the system" + Style.RESET_ALL)
    choice = input(Fore.GREEN + "Enter the choice items: " + Style.RESET_ALL).strip()
    return choice

def us_cancel(value):
    return value.lower().strip() in ['cancel' , 'exit' , '-1' ]

def menu_stu(ID_stu , username):
    student = st.daneshjo(ID_stu)
    uplo = trm.final_registration()
    login_system = log.logins()
    clear_screen()
    while True:
        clear_screen()
        print(Fore.MAGENTA + f"welcom {username}" + Style.RESET_ALL)
        print("\n" + Fore.BLUE + "="*45)
        print("----STUDENT MENU----")
        print("="*45 + Style.RESET_ALL)
        print(Fore.CYAN + "1)View list of offered courses" + Style.RESET_ALL)
        print(Fore.CYAN + "2)Request to take a course" + Style.RESET_ALL)
        print(Fore.CYAN + "3)View request status" + Style.RESET_ALL)
        print(Fore.CYAN + "4)Submit the request again" + Style.RESET_ALL)
        print(Fore.CYAN + "5)Request thesis defense" + Style.RESET_ALL)
        print(Fore.CYAN + "6)Registration of thesis documents" + Style.RESET_ALL)
        print(Fore.CYAN + "7)Uploading thesis files (PDF , Image)" + Style.RESET_ALL)
        print(Fore.CYAN + "8)Search the archive" + Style.RESET_ALL)
        print(Fore.CYAN + "9)Change password" + Style.RESET_ALL)
        print(Fore.RED + "10)Exit" + Style.RESET_ALL)
        print(Fore.BLACK + "*"*45 + Style.RESET_ALL)

        choice = input(Fore.GREEN + "Enter the choice: " + Style.RESET_ALL).strip()

        if choice == "1" :
            leson = f.files().read_as_file(f.files().Courses_offered)["Lessons"]
            print(Fore.YELLOW + "\nList lesons: " + Style.RESET_ALL)
            for l in leson:
                print(f"ID:{l['Un_ID']} || {l['Title']} || ostad:{l['Ostad']} || ID ostad:{l['ID_ostad']} || {l['Year']} || {l['Half_year']} || capaciy:{l['Capacity']} || refrenc:{l['reference']} || jlasat:{l['Number_of_sessions']} || vahed:{l['Unit']}")
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "2" :
            ID_leson_in = input(Fore.GREEN + "Enter ID leson mored nazar (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_leson_in):
                print(Fore.RED + "User canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            req = student.requests(ID_leson_in)
            if req:
                print(Fore.GREEN + "Course request sent successfully!" + Style.RESET_ALL)
            else:
                reqs = student.view_satus()
                if any(r["ID_stu"] == student.ID_stu and r["status"] == "Approved" for r in reqs):
                    print(Fore.RED + "You already have an approved course request! Cannot request another." + Style.RESET_ALL)
                else:
                    print(Fore.RED + "Request sabt nashod ya ID leson invalid or capacity full!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "3" :
            requs = student.view_satus()
            print(Fore.YELLOW + "\n----YOUR REQUESTS----" + Style.RESET_ALL)
            if requs:
                for re in requs:
                    sta_color = Fore.GREEN if re['status'] == 'Approved' else Fore.RED if re['status'] == 'Rejected' else Fore.YELLOW
                    print(f"ID_request:{re['Un_ID']} || type:{re['type_request']} || date:{re['date']} || status:{sta_color}{re['status']}{Style.RESET_ALL}")
            else:
                print(Fore.RED + "Requests not found!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "4" :
            ID_requ = input(Fore.GREEN + "Enter the ID request reject shodeh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_requ):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            req_again = student.request_again(ID_requ)
            if req_again == True:
                print(Fore.GREEN + "Request again sent successfully!" + Style.RESET_ALL)
            else:
                reqs = student.view_satus()
                if any(r["ID_stu"] == student.ID_stu and r["status"] == "Approved" for r in reqs):
                    print(Fore.RED + "You already have an approved course request! Cannot request another." + Style.RESET_ALL)
                else:
                    print(Fore.RED + "The request was unsuccessful!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "5" :
            ID_req = input(Fore.GREEN + "Enter ID request approved (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_req):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            title = input(Fore.GREEN + "Enter title for defense (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(title):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            date = datetime.datetime.now().strftime("%Y-%m-%d")
            requset_defa = student.request_defense(ID_req, date, title)
            if requset_defa:
                print(Fore.GREEN + "Defense request submitted!" + Style.RESET_ALL)
            else:
                print(Fore.RED + "request defa unsuccessful!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "6" :
            requs = student.view_satus()
            if not any(r['status'] == 'Approved' for r in requs):
                print(Fore.RED + "No approved request! Cannot register thesis documents." + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            ID_py = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_py):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            title_p = input(Fore.GREEN + "Enter the title payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(title_p):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            if len(title_p) > 200:
                print(Fore.RED + "Title too long! Maximum 200 characters." + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            chkideh = input(Fore.GREEN + "Enter the abstract (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(chkideh):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            if len(chkideh) > 500:
                print(Fore.RED + "Abstract too long! Maximum 500 characters." + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            kyeword = input(Fore.GREEN + "Enter the keywords (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(kyeword):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            kyewords = [k.strip() for k in kyeword.split(",") if k.strip()]
            yer = input(Fore.GREEN + "Enter the year (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(yer):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            try:
                year = int(yer)
                if year < 1300 or year > 1500:
                    print(Fore.RED + "Year must be between 1300 and 1500!" + Style.RESET_ALL)
                    input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                    continue
            except ValueError:
                print(Fore.RED + "Year must be a number!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            seas = input(Fore.GREEN + "Enter the season (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(seas):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            document = uplo.input_data(ID_py, student.ID_stu, title_p, chkideh, kyewords, year, seas)
            if document:
                print(Fore.GREEN + "Information registered!" + Style.RESET_ALL)
            else:
                print(Fore.RED + "Error at save info!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "7" :
            requs = student.view_satus()
            if not any(r['status'] == 'Approved' for r in requs):
                print(Fore.RED + "No approved request! Cannot register thesis documents." + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            ID_p = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_p):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            print(Fore.BLUE + "\n1)Upload PDF" + Style.RESET_ALL)
            print(Fore.BLUE + "2)Upload image Persian" + Style.RESET_ALL)
            print(Fore.BLUE + "3)Upload image English" + Style.RESET_ALL)
            print(Fore.RED + "4)Back menu" + Style.RESET_ALL)
            pas = input(Fore.GREEN + "Enter the choice (or cancel and go back):" + Style.RESET_ALL).strip()
            if pas in ['4','cancel','exit']:
                continue
            if pas == "1":
                path1 = input(Fore.GREEN + "Enter the path pdf file (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(path1):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                else:
                    uplo.input_pdf(ID_p , path1)
            elif pas == "2":
                path2 = input(Fore.GREEN + "Enter the path image Persian (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(path2):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                else:
                    uplo.input_img_jfa(ID_p , path2)
            elif pas == "3":
                path3 = input(Fore.GREEN + "Enter the path image English (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(path3):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                else:
                    uplo.input_img_jeng(ID_p , path3)
            else:
                print(Fore.RED + "invalid choice!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "8" :
            print(Fore.YELLOW + "Search Thesis Archive (Enter to skip fields)" + Style.RESET_ALL)
            tit = input(Fore.GREEN + "Enter the title (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(tit):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            pro_name = input(Fore.GREEN + "Enter the name ostad (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(pro_name):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            key = input(Fore.GREEN + "Enter the keyword (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(key):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            name_nav = input(Fore.GREEN + "Enter the name nevisandeh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(name_nav):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            yar = input(Fore.GREEN + "Enter the year (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(yar):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            serch = uplo.Search_archive(title= tit or None , pro_name= pro_name or None , kyeword= key or None , nev_name= name_nav or None ,year= yar or None )
            if serch:
                print(Fore.GREEN + f"\n {len(serch)} result found:" + Style.RESET_ALL)
                for s in serch:
                   print(Fore.YELLOW + f"title:{s['title']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"abstract:{s['abstract']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"text:{s['text']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"kyewords:{s['kyewords']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"author:{s['author']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"year / Half_year: {s['year / Half_year']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"Judges:{s['Judges']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"Supervisor:{s['Supervisor']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"link_downlod:{s['link_downlod']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"scor:{s['scor']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + "="*40 + Style.RESET_ALL)
            else:
                print(Fore.RED + "serch not found!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "9" :
            pas_old = input(Fore.GREEN + "Enter the old password (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(pas_old):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            new_pas = input(Fore.GREEN + "Enter the new password (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(new_pas):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            login_system.Change_password(username , pas_old , new_pas)
            input(Fore.CYAN + "Press Enter to continue..." + Style.RESET_ALL)
        elif choice == "10" :
            print(Fore.RED + "\n log out ....." + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to home..." + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "invalid choice!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)



def menu_pro(ID_pro , username):
    ostad = pr.professor(ID_pro)
    uplod = trm.final_registration()
    login_sys = log.logins()
    clear_screen()
    while True:
        clear_screen()
        print(Fore.MAGENTA + f"welcom {username}" + Style.RESET_ALL)
        print("\n" + Fore.BLUE + "="*45)
        print("----PROFESSOR MENU----")
        print("="*45 + Style.RESET_ALL)
        print(Fore.CYAN + "1)View course request list" + Style.RESET_ALL)
        print(Fore.CYAN + "2)Review the request" + Style.RESET_ALL)
        print(Fore.CYAN + "3)Check thesis documents" + Style.RESET_ALL)
        print(Fore.CYAN + "4)Registration of a new defense session" + Style.RESET_ALL)
        print(Fore.CYAN + "5)Register defense scores" + Style.RESET_ALL)
        print(Fore.CYAN + "6)Defense and Archives Assessment" + Style.RESET_ALL)
        print(Fore.CYAN + "7)View my students" + Style.RESET_ALL)
        print(Fore.CYAN + "8)Search the archive" + Style.RESET_ALL)
        print(Fore.CYAN + "9)Change password" + Style.RESET_ALL)
        print(Fore.RED + "10)Exit" + Style.RESET_ALL)
        print(Fore.BLACK + "*"*45 + Style.RESET_ALL)

        choice = input(Fore.GREEN + "Enter the choice: " + Style.RESET_ALL).strip()

        if choice == "1":
            ostad.view_list_requests()
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
        elif choice == "2":
            req_ID = input(Fore.GREEN + "\nEnter the request ID (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(req_ID):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            rad_taeed = input(Fore.GREEN + "Enter (1) if Approve (2) if Reject (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(rad_taeed):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            if rad_taeed == "1":
                ostad.requesta_status(req_ID , re_stats=True)
            elif rad_taeed == "2":
                ostad.requesta_status(req_ID , re_stats=False)
            else:
                print(Fore.RED + "invalid choice!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "3":
            py_ID = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(py_ID):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            rep = input(Fore.GREEN + "Do you want to approve the documents?(y / yes / n / no): " + Style.RESET_ALL).strip().lower()
            if us_cancel(rep):
                print(Fore.RED + "User canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            approved = rep in ['y', 'yes']
            result = ostad.status_asnad(py_ID, approved=approved)
            if result:
                print(Fore.GREEN + "Document status updated successfully!" + Style.RESET_ALL)
            else:
                print(Fore.RED + "Error updating document status! Please check the thesis ID or registered information." + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "4":
            ID_py = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(ID_py):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            date = input(Fore.GREEN + "Enter the date format:YYYY-MM-DD  (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(date):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            internal = input(Fore.GREEN + "Enter the ID internal referee (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(internal):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            foreign = input(Fore.GREEN + "Enter the ID foreign referee (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(foreign):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "Press Enter to continue..." + Style.RESET_ALL)
                continue
            ostad.defense(ID_py , date , internal , foreign)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "5":
            pi_ID = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(pi_ID):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            try:
                in_scor = input(Fore.GREEN + "Enter the scor internal referee (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(in_scor):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                    input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                    continue
                in_score = float(in_scor)
                ot_scor = input(Fore.GREEN + "Enter the scor foreign referee (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(ot_scor):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                    input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                    continue
                ot_score = float(ot_scor)
                ostad.score_registration(pi_ID , in_score , ot_score)
            except ValueError:
                print(Fore.RED + "invalid scor entered!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)


        elif choice == "6":
            Py_id = input(Fore.GREEN + "Enter the ID payan nameh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(Py_id):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            attendees = [] 
            print(Fore.YELLOW + "Enter the list of attendees (one by one). Enter 'done' when finished." + Style.RESET_ALL)
            while True:
                name = input(Fore.GREEN + "Enter the name attendees (or cancel and go back):" + Style.RESET_ALL).strip()
                if us_cancel(name) or name.lower() == "done":
                    break
                if name:
                     attendees.append(name)
                if len(attendees) == 0 :
                    repit = input(Fore.YELLOW + "not attendees in list. do you approve?(y / yes): " + Style.RESET_ALL).strip().lower()
                    if repit not in ['y' , 'yes']:
                         continue
                    
            res = input(Fore.GREEN + "Enter the status payan nameh (pass / defense_again) (or cancel and go back):" + Style.RESET_ALL).strip().lower()
            if us_cancel(res):
                    print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                    input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                    continue
            if res not in ["pass" , "defense_again"]:
                res = "pass"
            
            ostad.evaluation_j_defa(Py_id , attendees , res)
            print(Fore.GREEN + "payan nameh archived successfully!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "7":
            ostad.stu_manage()
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "8":
            print(Fore.YELLOW + "Search Thesis Archive (Enter to skip fields)" + Style.RESET_ALL)
            tit = input(Fore.GREEN + "Enter the title (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(tit):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            pro_name = input(Fore.GREEN + "Enter the name ostad (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(pro_name):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            key = input(Fore.GREEN + "Enter the keyword (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(key):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            name_nav = input(Fore.GREEN + "Enter the name nevisandeh (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(name_nav):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            yar = input(Fore.GREEN + "Enter the year (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(yar):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            serch = uplod.Search_archive(title= tit or None , pro_name= pro_name or None , kyeword= key or None , nev_name= name_nav or None ,year= yar or None )
            if serch:
                print(Fore.GREEN + f"\n {len(serch)} result found:" + Style.RESET_ALL)
                for s in serch:
                   print(Fore.YELLOW + f"title:{s['title']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"abstract:{s['abstract']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"text:{s['text']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"kyewords:{s['kyewords']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"author:{s['author']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"year / Half_year: {s['year / Half_year']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"Judges:{s['Judges']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"Supervisor:{s['Supervisor']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"link_downlod:{s['link_downlod']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + f"scor:{s['scor']}" + Style.RESET_ALL)
                   print(Fore.YELLOW + "="*40 + Style.RESET_ALL)
            else:
                print(Fore.RED + "serch not found!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "9":
            pas_old = input(Fore.GREEN + "Enter the old password (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(pas_old):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            new_pas = input(Fore.GREEN + "Enter the new password (or cancel and go back):" + Style.RESET_ALL).strip()
            if us_cancel(new_pas):
                print(Fore.RED + "user canceled!" + Style.RESET_ALL)
                input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
                continue
            login_sys.Change_password(username , pas_old , new_pas)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)

        elif choice == "10":
            print(Fore.RED + "\n log out ....." + Style.RESET_ALL)
            input(Fore.CYAN + "Press Enter to home..." + Style.RESET_ALL)
            break
        else:
            print(Fore.RED + "invalid choice!" + Style.RESET_ALL)
            input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)



def page_login():
    clear_screen()
    print(Fore.YELLOW + "----Login to the system----" + Style.RESET_ALL)
    print(Fore.BLACK + "*"*40 + Style.RESET_ALL)
    username = input(Fore.GREEN + "Enter the user name:" + Style.RESET_ALL).strip()
    if us_cancel(username):
        return
    password = input(Fore.GREEN + "Enter the password:" + Style.RESET_ALL).strip()
    if us_cancel(password):
        return
    
    login_sys = log.logins()
    login = login_sys.log(username , password)

    if not login:
        print(Fore.RED + "Login failed. Wrong username or password." + Style.RESET_ALL)
        input(Fore.CYAN + "\nPress Enter to try again..." + Style.RESET_ALL)
        return
    
    file = f.files()
    person = file.read_as_file(file.Persons_file)
    data = person.get("Students", []) + person.get("Professors", [])
    perons = next((p for p in data if p["user_name"] == username ) , None)

    if not perons:
        print(Fore.RED + "User not found in database." + Style.RESET_ALL)
        input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)
        return
    if "ID_daneshjo" in perons:
        menu_stu(perons["ID_daneshjo"] , username)
    elif "ID_ostad" in perons:
        menu_pro(perons["ID_ostad"] , username)

while True :
    welcom()
    choice_c = hom_page()
    if choice_c == "1":
        page_login()
    elif choice_c == "2":
        clear_screen()
        print(Fore.MAGENTA + "The end!" + Style.RESET_ALL)
        break
    else:
        print(Fore.RED + "invalid choice!" + Style.RESET_ALL)
        input(Fore.CYAN + "\nPress Enter to continue..." + Style.RESET_ALL)    