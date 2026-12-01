from sqlalchemy import select
from database import session_local
from models import *

def colleges_crud_ops():
    while True:
            print('''
====== CRUD OPERATIONS FOR COLLEGES ======
1.) Add a new college
2.) Update a college detail
3.) Delete a college
4.) Back
Please enter the number only:''')
            crud_input = str(input("> ")).strip()

            match crud_input:
                case "1":
                      while True:
                            while True:
                                print("Enter College Codes (use 0 to Cancel)")
                                code_input = str(input("> ")).strip()
                                if code_input == "0": break
                                elif not code_input: print("Code could not be blank")
                                else: break
                            while True:
                                print("Enter College Name (use 0 to Cancel)")
                                name_input = str(input("> ")).strip()
                                if name_input == "0": break
                                elif not name_input:print("Name could not be blank")
                                else: break
                            
                            with session_local() as session: 
                                college = Colleges.create(session, college_code=code_input, college_name=name_input)

                                print("==================================================")
                                print(f"The College {name_input} was  successfully added.")
                                print("==================================================")
                                break
 
                case "2":
                      while True:
                        with session_local() as session: 
                            colleges = Colleges.get_all(session)

                            for idx, college in enumerate(colleges):
                                    # print(f"{idx + 1}. {college["college_code"]} - {college["college_name"]}")
                                    print(f"{idx + 1}. {college.college_code} - {college.college_name}")

                            print("0. Back")
                            print("Select a college to modify")
                            select_input = str(input("> ")).strip()
                            if select_input.isdigit():
                                    selected_idx = int(select_input) - 1

                                    if select_input == "0": break
                                    elif 0 <= selected_idx < len(colleges):
                                        select_college = colleges[selected_idx]
                                         
                                        selected_college = Colleges.get_by_code(session, select_college.college_code)
                                        updated_code = input(f"Enter updated code ({selected_college.college_code}): ").strip()
                                        updated_name = input(f"Enter updated name ({selected_college.college_name}): ").strip()

                                        # Preserve existing values if input is empty
                                        updated_code = updated_code or selected_college.college_code
                                        updated_name = updated_name or selected_college.college_name

                                        selected_college.update(
                                            session,
                                            college_code=updated_code,
                                            college_name=updated_name,
                                        )

                                        print("==================================================")
                                        print("College successfully updated!")
                                        print("==================================================")
                                        break

                                    else: print("Invalid selection.")
                            else: print("Please enter a valid number.")

                case "3":
                    while True:
                        with session_local() as session: 
                            colleges = Colleges.get_all(session)

                            for idx, college in enumerate(colleges):
                                    print(f"{idx + 1}. {college.college_name}")

                            print("Enter the number of the college to delete.")
                            select_input = str(input("> ")).strip()
                            if select_input.isdigit():
                                    selected_idx = int(select_input) - 1

                                    if 0 <= selected_idx < len(colleges):
                                        select_college = colleges[selected_idx]
                                        selected_college = Colleges.get_by_code(session, select_college.college_code)

                                        print("==================================================")
                                        print(f"Deleted {selected_college.college_code} - {selected_college.college_name}")
                                        print("==================================================")

                                        if selected_college: selected_college.delete(session)
                                        break
                                    else: print("College not found.")
                            else: print("Invalid selection.")
                case "4": 
                      break
                case _: 
                      print("> CHOICE NOT FOUND PLEASE TRY AGAIN.")
                    
def depts_crud_ops():
     print("Coming soon.....")
#     while True:
#             print('''
# ====== CRUD OPERATIONS FOR DEPARTMENTS ======
# 1.) Add a new department
# 2.) Update a department detail
# 3.) Delete a department
# 4.) Back
    
# Please enter the number only:
#     ''')


def programs_crud_ops():
    print("Coming soon.....")
#     while True:
#              print('''
# # ====== CRUD OPERATIONS FOR PROGRAMS ======
# # 1.) Add a new program
# # 2.) Update a program detail
# # 3.) Delete a program
# # 4.) Back
    
# # Please enter the number only:
#     ''')

def main():
    while True:
        print('''
====== CRUD OPERATIONS SAMPLES======
1.) Colleges
2.) Departments
3.) Programs
4.) Exit
Please enter the number only:''')

        user_input = str(input(">  ")).strip()
        match user_input: 
            case "1":
                colleges_crud_ops()
            case "2":
                depts_crud_ops()
            case "3":
                programs_crud_ops()
            case "4":
                  break
            case _: 
                  print("> CHOICE NOT FOUND PLEASE TRY AGAIN.")


# with session_local() as session:
#     colleges = session.scalars(select(Colleges)).all()
#     # department = session.scalars(select(Departments)).
#     # faculties = session.scalars(select(Faculties)).all()
#     # colleges = select(Colleges)
#     # faculties = select(Faculties).where(Faculties.user.has(Users.email == "example@gmail.com"))
#     # departments = select(Departments).where(Departments.colleges.has(Colleges.college_code == "COE"))
#     faculties = session.scalars(select(Faculties).where(Faculties.user.has(Users.email == "example@gmail.com"))).all()
#     departments = session.scalars(select(Departments).where(Departments.colleges.has(Colleges.college_code == "CE"))).all()

#     for college in colleges:
#         print(college.college_code, college.college_name)

#     if (len(faculties) == 0):  print("No faculty registered")
#     else:
#         for faculty in faculties: 
#             print(f"{faculty.faculty_no}\n {faculty.user.first_name} {faculty.user.last_name}")

#     if(len(departments) == 0): print("No departments listed on COE")
#     else: 
#         for depts in departments:
#             print(f"{depts.department_code} - {depts.department_name} : {depts.colleges.college_name}")


if __name__ == "__main__":
    main()
