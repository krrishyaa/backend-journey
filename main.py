employees = []
def add_employee():
    name=input("Enter name of the employee:")
    employees.append(name)
    print("employee added")

def show_employee():
  for emp in employees:
   print(emp)


while True:
  print("\n1.Add employees:")
  print("\n2.show employees:")
  print("\n3.exit")
  choice = input("Choose option: ")
  if choice == "1":
        add_employee()
  elif choice == "2":
        show_employee()
  elif choice == "3":
        break
  else:
        print("Invalid option")