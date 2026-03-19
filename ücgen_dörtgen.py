sekil=input("sekili giriniz:")

if sekil=="dörtgen":
    k1=int(input("1.kenar"))
    k2=int(input("2.kenar"))
    k3=int(input("3.kenar"))
    k4=int(input("4.kenar"))

    if(k1==k2 and k1==k3 and k1==k4):
        print("kare")
    elif(k1==k3 and k2==k4):
        print("dikdörtgen")
    else:
        print("dörtgen")



elif sekil=="üçgen":
    k1=int(input("1.kenar"))
    k2=int(input("2.kenar"))
    k3=int(input("3.kenar"))
    if(abs(k1+k2)>k3 and abs(k1+k3)>k2 and abs(k2+k3)>k1):
        if(k1==k2 and k1==k3):
            print("eşkaner üçgen")

        elif((k1==k2 and k1!=k3) or (k1==k3 and k1!=k2) or (k2==k3 and k2!=k1)):
            print("ikizkenar üçgen")

        else:
            print("üçgen belirtmiyor")


else:
    print("geçersiz şekil")


