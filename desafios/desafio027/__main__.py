from personagens_rpg import *

def main():
    p1=Wariror("Kratos",1000)
    p2=Wizard("Merlin",3000)
    p1.attack(p2,10)
    p1.heal()
    p1.attack(p1,20000)
    p2.heal()



if __name__ == "__main__":
        main()