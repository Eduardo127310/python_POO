from ex010 import Assessment
from rich import print,inspect
def main():
    av1 = Assessment("Pedro","Matemática")
    av1.notice = 5.5
    print(f"{av1.name} tirou {av1.notice} em {av1.discipline}")
    #inspect(av1, private = True)


if __name__ ==  "__main__":
    main()

