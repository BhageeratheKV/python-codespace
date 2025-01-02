patients=[]
def manage_patient(action):
    if action=='add':
        patients.append({
            'ID':input("enter patient ID:"),
            'Name':input("enter patient Name:"),
            'Age':input("enter patient Age:"),
            'Disease':input("enter patient Disease:")})
        print("\n patient added successfully!\n")
    elif action=='display')
        print("\n ---list of patient---")
        if not patients:
            print("no patient in the system.\n")
        else:
            for p in patients:
                print(f"ID:{p['ID']},Name:{p['Name']},Age:{p['Age']},Disease:{p['Disease']}")
            print()
    elif action=='search':
        patient_ID=input("enter patient ID to search":)
        for p in patients:
            if p['ID']==patient_ID:
                print(f"\n ID:{p['ID']},Name:{p['Name']},Age:{p['Age']},Disease:{p['Disease']}\n")
                return
        print('\n patient not found!\n')
    elif action=='delete':
       patient_ID=input("enter patient ID to delete:")
       for p in patients:
           if p['ID']==patient_id:
            patients.remove(p)
            print("\n patient deleted successfully:\n")
            return
    print("\n patient not found!\n")
def main():
    actions={'1':'add','2':'display','3':'search','4':'delete'}
    while True:
        print("\n====Hospital Management System====")
        print("1. Add patient")
        print("2. Display patient")
        print("3. Search patient")
        print("4. delete patient")
        print("5. Exit")
        choice=input()
        if choice in actions:
            manage_patient(actions[choice])
        elif choice=='5':
            print("\n thank you for using the systen.Goodbye!\n")
            break
        else:
            print("/n invalid choice,please try again! \n")
if__name__=="__main__":
    main()                   