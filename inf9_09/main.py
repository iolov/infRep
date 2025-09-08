from cmath import sqrt


def fir (g):
    k =3.14*g
    d = 3.14*(g/2)**2
    return f"длина окружности:{k},площадь:{d}"
def sec(g,b,c):
    s = g*b*2+g*c*2+c*b*2
    return f"обьем:{g*b*c},площадь поверхности:{s}"
def thd(j,l):
    return f"среднее геометрическое{sqrt(j*l)}"
def frd(u,i):
    c = sqrt(u**2+i**2)
    per = u+i+c
    pol = per/2
    sq = sqrt(pol*(pol-u)*(pol-i)*(pol-c))
    return f"гипотенуза:{c},периметр:{per},площадь:{sq}"
def perevert(v,r):
    h = r
    r = v
    v= h
    return f"теперь a = {v},b = {r}"

a = int(input("введите номер задания\n1-окружность\n2-паралелепипед\n3-среднее геометрическое\n4-прямоугольный треугольник\n5-изменение значения"))
match a:
    case 1:
        q = int(input("введите диаметр окружности"))
        print(fir(q))
    case 2:
        q = int(input("высота"))
        h = int(input("длина"))
        k = int(input("ширина"))
        print(sec(q,h,k))
    case 3:
        p = int(input("первое число"))
        h = int(input("второе число"))
        print(thd(p,h))
    case 4:
        p = int(input("первый катет"))
        ssg = int(input("второй катет"))
        print(frd(p,ssg))
    case 5:
        a = input("введите а")
        b = input("введите b")
        print(perevert(a,b))