from ex009 import Assessment
from rich import print,inspect
def main():
    av1 = Assessment("Pedro","Matemática")
    av1.set_notice(7.4)
    print(f"{av1.name} tirou {av1.get_notice()} eem {av1.discipline}")
    #inspect(av1, private = True)


if __name__ ==  "__main__":
    main()


