#json as db
import json

FILENAME="students.json"
#for loading data to json file
def load_data():
	try:
	    with open(FILENAME,'r') as f:
		    return json.load(f)
	except FileNotFoundError:
		return []
	except json.JSONDecodeError:
		return []
#student adding function
def add_student(data):
	sid=input("Enter ID: ")
	name=input("Enter student name: ")
	age=input("Enter Student age: ")
	branch=input("Enter Branch: ")
	cgpa=input("Enter student CGPA: ")
	data.append({
	"ID": sid,
	"name":name,
	"age":age,
	"branch":branch,
	"cgpa":cgpa
		})
	print("student detail added successfully")

#saving details into json 
def save_details(data):
	with open(FILENAME,'w') as f:
		json.dump(data,f,indent=4)
	print("Students details saved successfully")

#displaying student data available
def display_students(data):
	if not data:
		print("No data found")
		return
	print("\n===Student Records===")
	for s in data:
		print(f'Id:{s["ID"]},name:{s["name"]},age:{s["age"]},branch:{s["branch"]},cgpa:{s["cgpa"]}')

#search for particular student data
def search_student(data):
	sid=input("Enter required student id:")
	for s in data:
		if s["ID"]==sid:
			print(f' found -> {s}')
			return
	print("No student found with this id!")

#updating the student details
def update_student(data):
	upd=input("Enter student id to update:")
	for s in data:
		if s["ID"]==upd:
			s["name"]=input("Enter new name:")
			s["age"]=input("Enter new age:")
			s["branch"]=input("Enter new branch:")
			s["cgpa"]=input("Enter new cgpa:")
			print("student details updated successfully!")
			return
	print("There is no student with this id")

#removing particular student data
def delete_student(data):
	sid=input("Enter the student id to delete:")
	for s in data:
		if s["ID"]==sid:
			data.remove(s)
			print("Student removed from the record successfully")
			return
	print("no student found with this id")

def main():
	#assigning json file to student variable
	students=load_data()
	
	while True:
		print("\n=====Students Menu====")
		print("1.Add student")
		print("2.Display Students")
		print("3.Search Student")
		print("4.Update Student")
		print("5.Delete Student")
		print("6.Save & Exit")
		choice=int(input("Enter the option:"))
		if choice==1:
			add_student(students)
		elif choice==2:
			display_students(students)
		elif choice==3:
			search_student(students)
		elif choice==4:
			update_student(students)
		elif choice==5:
			delete_student(students)
		elif choice==6:
			save_details(students)
			break
		else:
			print("Choose the corect option")

main()