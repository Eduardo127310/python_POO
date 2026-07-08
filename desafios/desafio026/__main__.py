from funcionarios import *
def main():
    f1=HourlyWorker(12,200,"Paulo")
    f1.salary_calculation()
    print(f1.analyze_salary())

    f2=MonthlyEmployee("Amanda",9500)
    f2.salary_calculation()
    print(f2.analyze_salary())
if __name__ == "__main__":
    main()