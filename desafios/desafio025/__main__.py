from Transport import *
from rich.table import Table
def main():
    dist=10
    delivery=Drone(dist)
    #print(f"Frete do {type(delivery).__name__} em {dist}Km = {delivery.calc_frete()}")#

    list=[Motocycle(dist),Truck(dist),Drone(dist)]
    tabela1 = Table(title="Tabela de Fretes")
    tabela1.add_column("Distância")
    tabela1.add_column("Tipo")
    tabela1.add_column("Frete")
    tabela1.add_row(f"Km{dist}","Moto",f"{list[0].calc_frete()}")
    tabela1.add_row(f"Km{dist}","Caminhão",f"{list[1].calc_frete()}")
    tabela1.add_row(f"Km{dist}","Drone",f"{list[2].calc_frete()}")
    print(tabela1)


if __name__ == "__main__":
    main()

