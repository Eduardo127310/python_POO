from student_and_teacher import *



def main():
    a1=Student("Maria",2000,'ADM')
   # a1.age = 45
    a1.birth = 2010
    a1.course = "ADM"
    a1.add_courses("MODA")




    inspect(a1,private=True,methods=True)


if __name__ == "__main__":
    main()