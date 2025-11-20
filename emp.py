import sys
if len(sys.argv)!=5:
  print("Usage: python emp.py <name> <empid> <salary> <exp>")
  sys.exit(1)
script_name=sys.argv[0]
name=sys.argv[1]
empid=sys.argv[2]
salary=sys.argv[3]
exp=sys.argv[4]
print("Script Name is:",script_name)
print("Employee Name is:",name)
print("EmpID is:",empid)
print("Employee salary is:",salary)
print("Employee experience is:",exp)