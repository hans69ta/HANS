#Regenar reporte

import os
os.system("cls")

zapato_sport_cordo= 19.90
pilas= 1,60
cepillo_dientes= 3,00
naranjas_granel=0,79
galletas= 2,69

def calcular_total(zapato_sport_cordo,pilas,cepillo_dientes,naranjas_granel,galletas):
    total=zapato_sport_cordo+pilas+cepillo_dientes+naranjas_granel+galletas
    return total
    def imprimir_reporte(zapato_sport_cordo,pilas,cepillo_dientes,naranjas_granel,galletas,total):
        print("************CAREFOUR*************")
        print("            PULIANAS             ")
        print("*CIF A-28455270   TLF.:95889990* ")
        print()
        print()
    
        print("Zapato sport cordo: S/.",zapato_sport_cordo)
        print("Pilas: S/.",pilas)
        print("Cepillo de dientes: S/.",cepillo_dientes)
        print("Naranjas a granel: S/.",naranjas_granel)
        print("Galletas: S/.",galletas)
        print("Total a pagar: S/.",total)
        print("-----------------------------")




