from rectangle import *


def main():
    r=Rectangle(8,4)
    r.base=12
    r.height=33
    r.measures = (9,3)
    inspect(r,private=True,methods=True)
    print("\n")
    print(r.measures)


if __name__ == "__main__":
    main()

