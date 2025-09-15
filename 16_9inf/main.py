from cmath import sqrt


def fir (g,r):
    x = q+r
    z= q-r
    h= q*r
    m = (q**2)/(r**2)
    return f"сумма:{x},разность:{z},произведение:{h},часное квадратов:{m}"
def sec(g,b):
    s1 = 3.14*(g**2)
    s2 = 3.14*(b**2)
    return f"площадь кольца:{s1-s2}"
def thd(j):
    return f"метры:{j//100},сантиметры{j%100}"
def frd(v1,v2,s,t):
    Dv=abs(v1+v2)
    s2 = s+Dv*t
    return f"растояние:{s2}"
def perevert(v):
    su=int(v[0])+int(v[1])
    proizv=int(v[0])*int(v[1])
    return f"сумма:{su},произведение:{proizv}"
def perevert2(v):
    su=(v[1])+(v[0])
    return f"число:{su}"
def rast(x1,y1,x2,y2):
    distans = sqrt((abs(x1-x2)**2 + abs(y1-y2)**2))
    return f"растояние:{distans}"

a = int(input("введите номер задания\n1-два числа\n2-два круга\n3-растояние L\n4-сскорость\n5-двузначное число\n6-перестановка цифр\n7-координаты двух точек"))
match a:
    case 1:
        q = int(input("первая точка"))
        r = int(input("вторая точка"))
        print(fir(q,r))
    case 2:
        q = int(input("R1"))
        h = int(input("R2"))
        print(sec(q,h))
    case 3:
        p = int(input("растояние в см"))
        print(thd(p))
    case 4:
        p = int(input("V1"))
        ssg = int(input("V2"))
        sss = int(input("S"))
        ssi = int(input("T"))
        print(frd(p,ssg,sss,ssi))
    case 5:
        a = input("введите число")
        print(perevert(a))
    case 6:
        a = input("введите число")
        print(perevert2(a))
    case 7:
        x1,y1 = map(int,input("введите x и y для первой точки через пробел ").split())
        x2,y2 = map(int,input("введите x и y для второй точки через пробел ").split())
        print(rast(x1,y1,x2,y2))