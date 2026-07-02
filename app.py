import json
import os

Data_Folder = "data"
Data_File = os.path.join(Data_Folder, "karvands.json")
Report_File = os.path.join(Data_Folder, "report.json")



def save_data(data):
    with open(Data_File, "w") as f:
        json.dump(data, f, indent=4)


def file_and_folder_initilizer():
    if not os.path.exists(Data_Folder):
        os.makedirs(Data_Folder)

    if not os.path.exists(Data_File):
        data = {"bootcamp": {}, "karvands": []}
        save_data(data)


def load_data():
    try:
        with open (Data_File, "r") as file:
            data = json.load(file)
            return data
    except:
        data = {"bootcamp": {}, "karvands": []}
        return data


def id_generator(karvands):
    if len(karvands) == 0:
        return 1
    else:
        new_karvand_id = karvands[-1]["id"]
        new_karvand_id += 1
        return new_karvand_id


def add_karvand():
    karvands_data = load_data()

    full_name = input("Please Enter Full name: \n")
    email = input("Please Enter Email Address: \n")
    city = input("Please Enter City: \n")
    degree = input("Please Enter Degree: \n")
    field = input("Please Enter Field Of Study: \n")

    skills = []
    while True:
        skill_name = input("Please Enter Skill name: \n")
        skill_level = input("Please Enter Skill level: \n")

        while True:
            score = input("Please Enter Skill score (0-100): ")
            if score.isdigit():
                score = int(score)
                if 0 <= score <= 100:
                    break
            print("Invalid score! Try again.")

        skills.append({
            "name": skill_name,
            "level": skill_level,
            "score": score
        })

        another = input("Add another skill? (y/n): ").strip().lower()
        if another != "y":
            break

    new_id = id_generator(karvands_data["karvands"])

    karvand = {
        "id": new_id,
        "full_name": full_name,
        "email": email,
        "city": city,
        "education": {
            "degree": degree,
            "field": field
        },
        "skills": skills
    }

    karvands_data["karvands"].append(karvand)
    save_data(karvands_data)

    print("Karvand Added Successfully.")


def show_karvands():
    data = load_data()

    if len(data["karvands"]) == 0:
        print("There is no Karvands")
        return

    for karvand in data["karvands"]:
        print("ID:", karvand["id"])
        print("Name:", karvand["full_name"])
        print("Email:", karvand["email"])
        print("City:", karvand["city"])

        print("Education:", karvand["education"]["degree"], "IN", karvand["education"]["field"])

        print("Skills:\n")
        for skill in karvand["skills"]:
            print(f"skill name: {skill['name']} / skill level: {skill['level']} / skill score: {skill['score']}")



def search_by_id():
    data = load_data()
    id_to_search = input("Please Enter the ID: ")
    if not id_to_search.isdigit():
        print ("ID is not valid")
        return
    else:
        id_to_search = int(id_to_search)
        for karvand in data["karvands"]:
            if id_to_search == karvand["id"]:
                # FIX: was returning silently before, never printed the found karvand
                print("ID:", karvand["id"])
                print("Name:", karvand["full_name"])
                print("Email:", karvand["email"])
                print("City:", karvand["city"])
                print("Education:", karvand["education"]["degree"], "IN", karvand["education"]["field"])
                print("Skills:\n")
                for skill in karvand["skills"]:
                    print(f"skill name: {skill['name']} / skill level: {skill['level']} / skill score: {skill['score']}")
                return karvand
        print ("Karvand Not Found")
        return


def search_by_skill():
    data = load_data()
    skill_to_search = input("Please Enter Skill name: \n")

    found = False

    for karvand in data["karvands"]:
        for skill in karvand["skills"]:
            if skill["name"].lower() == skill_to_search.lower():
                print("ID:", karvand["id"])
                print("Name:", karvand["full_name"])
                found = True
                break

    if not found:
        print(f"No karvand found with skill '{skill_to_search}'.")



def edit_karvand():
    data = load_data()
    karvand_id = input("Please Enter ID: ")

    if not karvand_id.isdigit():
        print("ID is not Valid")
        return

    karvand_id = int(karvand_id)

    for karvand in data["karvands"]:
        if karvand["id"] == karvand_id:
            karvand["email"] = input("New email: ")
            karvand["city"] = input("New city: ")
            karvand["education"]["degree"] = input("New degree: ")
            karvand["education"]["field"] = input("New field: ")

            save_data(data)
            print("Updated successfully.")
            return

    print("Karvand not found.")



def remove_karvand():
    data = load_data()

    karvand_id = input("Please Enter ID: ")

    if not karvand_id.isdigit():
        print("ID is NOT VALID")
        return

    karvand_id = int(karvand_id)

    for karvand in data["karvands"]:
        if karvand["id"] == karvand_id:
            data["karvands"].remove(karvand)
            save_data(data)
            print(f"Karvand with id = {karvand_id} was successfully deleted.")
            return

    print(f"There is no karvand with ID {karvand_id}.")
            

def report_generator():
    data = load_data()
    # fake change

    total_karvands_number = len(data["karvands"])

    karvand_cities = []
    total_skills_number = 0
    total_score = 0
    unique_skills = []

    for karvand in data["karvands"]:
        karvand_cities.append(karvand["city"])

        for s in karvand["skills"]:
            total_skills_number += 1
            total_score += s["score"]

            if s["name"] not in unique_skills:
                unique_skills.append(s["name"])

    unique_cities = list(set(karvand_cities))

    if total_skills_number == 0:
        score_average = 0
    else:
        score_average = total_score / total_skills_number

    print(f"Total number of karvands = {total_karvands_number}")
    print(f"List of unique cities = {unique_cities}")
    print(f"List of unique skills = {unique_skills}")
    print(f"Average score = {score_average}")

    report = {
        "total_karvands": total_karvands_number,
        "total_skills": total_skills_number,
        "average_skill_score": score_average,
        "cities": unique_cities,
        "unique_skills": unique_skills
    }

    with open(Report_File, "w") as f:
        json.dump(report, f, indent=4)



def main():

    file_and_folder_initilizer()
    while True:
        print("\n1. Add")
        print("2. Show all")
        print("3. Search by ID")
        print("4. Search by Skill")  # FIX: search_by_skill() was defined but never in the menu before
        print("5. Edit")
        print("6. Delete")
        print("7. Report")
        print("8. Exit")

        user_choice = input("Please Choose: ")

        if user_choice == "1":
            add_karvand()
        elif user_choice == "2":
            show_karvands()
        elif user_choice == "3":
            search_by_id()
        elif user_choice == "4":
            search_by_skill()  
        elif user_choice == "5":
            edit_karvand()
        elif user_choice == "6":
            remove_karvand()
        elif user_choice == "7":
            report_generator()
        elif user_choice == "8":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()