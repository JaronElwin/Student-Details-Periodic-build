import sys

if len(sys.argv) == 3:
     scriptname = sys.argv[0]
     name = sys.argv[1]
     rollno = sys.argv[2]
     print("User provided input values:")
else:
     scriptname = sys.argv[0]
     name = "Jaron"
     rollno = "101"
     print("No input given - using default values:")

print("Script Name:", scriptname)
print("Student Name:", name)
print("Roll Number:", rollno)

