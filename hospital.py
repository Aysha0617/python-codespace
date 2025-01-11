patients=[]
def manage_patient(action):
    if action=='add':
        patients.append({'id':input("enter patient id:"),'name':input("enter patient name:"),'age':input("enter patient age:"),'disease':input("enter patient disease:")})
        print("\npatient added successfully!\n")
    elif action=='display':
        print("\n-----list of patients-----")
        if not patients:
            print("no patients in the system\n")
        else:
            for p in patients:
                print(f"id:{p['id']},name:{p['name']},age:{p['age']},disease:{p['disease']}")
    elif action=='search':
        patient_id=input("enter patient id to search:")
        for p in patients:
            if p['id']==patient_id:
                print(f"\nid:{p['id']},name:{p['name']},age:{['age']},disease:{p['disease']}\n")
                return 
            print("\npatient not found!\n")
    elif action=='delete':
        patient_id=input("enter patient id to delete:")
        for p in patients:
            if p['id']==patient_id:
                patients.remove(p)
                print("\npatient deleted successfully!\n")
                return
            print("\n patient not found!\n")
def main():
    actions={'1':'add','2':'display','3':'search','4':'delete'}
    while True:
        print("\n======hospital management system=========")
        print("1.add patient")
        print("2.display patients")
        print("3.search patient")
        print("4.delete patients")
        print("5.exit")
        choice=input("enter your choice(1-5):")
        if choice in actions:
            manage_patient(actions[choice])
        elif choice=='5':
            print("\nthank you for using the system.goodbye!\n")
            break
        else:
            print("\ninvalid choice,please try again!\n")
main()