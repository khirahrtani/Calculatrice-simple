def sum(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b
def puiss(a,b):
    return a**b
while True:
    print(" 1 _____A+B______")
    print("2 ______A-B_________")
    print("3 ______AxB_______")
    print("4 _______A/B_______")
    print("5 _____A*B______")
    ch=int(input('Votre choix: '))
    if ch==1:
        a=float(input("A= "))
        b=float(input("B= "))
        print(sum(a,b))
    elif ch==2:
        a=float(input("A= "))
        b=float(input("B= "))
        print(sub(a,b))
    elif ch==3:
        a=float(input("A= "))
        b=float(input("B= "))
        print(mul(a,b))
    elif ch==4:
        a=float(input("A= "))
        while True:
            b=float(input("B= "))
            if b==0:
                print("Erreur")
                continue
            break
        print(div(a,b))
    elif ch==5:
        a=float(input("A= "))
        b=float(input("B= "))
        print(puiss(a,b))
    else:
        print("exit")
        break