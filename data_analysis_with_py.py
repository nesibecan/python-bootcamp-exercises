from astropy.io.fits import append
from numpy.core.defchararray import upper

print("hello world")
print("hello AI eraa")
print("""hskf
kfkjfd """)
string="veri babamızdır."
a= "veri" in string
len(string)
"hello AI eraa".split()
" ofofo ".strip()  #kırpar.
" ofofo".strip("o")
list=["a","b"]
list.append(100)
list

dict={"REG": [1,2,3]}

dict["REG"]
dict["REG"][1]


dict["REG"]=[2,3,4]
dict

import time

print("Yükleniyor", end="")

for i in range(8):
    time.sleep(0.6)  # Yarım saniye bekle
    print(".", end="", flush=True)

print("\nİşlem tamamlandı!")


def summer(arg1, arg2):
    """

    :param arg1:
    :param arg2:
    :return:
    """
    return arg1 + arg2

list_store=[]
def fonks (a,b):
    list_store.append(a)
    list_store.append(b)
    return list_store

fonks(1,2)

def number_check(number):
    if number == 10:
    print("number is 10")

number_check(11)
number_check(10)

def number_check(number):
    if number == 10:
     print("number is 10")
    else:
     print("number is not 10"),

number_check(11)

def number_check(number):
    if number >10:
        print("number is greater than 10")
    elif number <10: #elseif = 10 dan büyük değilse ve 10 dan küçük ise
        print("number is less than 10")
    else: #geri kalan tüm durumlar
        print("number is  equal to 10")

number_check(10)
number_check(11)
number_check(9)

#for döngüsü
salaries=[1000,2000,3000,4000,5000]
def new_salary(salary,zam_rate):
    return int(salary*zam_rate/100+salary)

new_salary(salaries[0],10)

for salary in salaries:
    print(new_salary(salary,20))

# Mini Uygulama : Mülakat Sorusu
#Amaç: Aşağıdaki şekilde string değiştiren bir fonksiyon yazmak istiyoruz.

#"hi my name is john and i am learning python"
#"Hi mY NaMe iS JoHn aNd i aM LeArNiNg pYtHoN"
string="hi my name is john and i am learning python"

#ÇİFT İNDEX BÜYÜK , TEK İNDEX KÜÇÜK OLACAK!
for i in range(len(string)):
    print(i)
#bu bize stringin index'lerinde dolaşmayı sağladı.
#çift mi tek mi anlamak için de matematikde bölümünden kalan olan ifadeyi python da % bununla gösterelim.
4%2==0
#True
def alternating(string):   #aşağıda enumarate ile daha  kolay hali var.ama bunu da bil!
    new_string=""
    for i in range(len(string)):
        if i%2==0:
            new_string += string[i].upper()  #+= bu ifadeyi ekle ve bu ifadenin yeni değeri olarak koru/kaydet.
        else:
            new_string += string[i].lower()
    print(new_string)

alternating(string)

"""def alter(string):
    new_string=""
    for i in range(len(string)):
        if i%2==0:
            new_string += string[i].upper()
    print(new_string)
    
string2="merhaba nasılsınız"
alter(string2)
MRAANSLII"""


salaries=[1000,2000,3000,4000,5000]
"""break ifadesi bir aranan koşul sağlandığında döngünün durmasını sağlar."""
for salary in salaries:
    if salary ==3000:
        break
    print(salary)
#1000,2000

"""continue ifadesi bir aranan koşul sağlandığında geç o ifadeyi görmezden gel analamına gelir"""
for salary in salaries:
    if salary ==4000:
        continue
    print(salary)
#1000,2000,3000,50000

""" while ifadesi -dığı sürece anlamaına gelir."""
number=1
while number <= 5:
    print(number)
    number+=1 #sayıya da 1 ekleyip yeniden atamaya devam et yani.sayı 5 den küçük olduğu sürece bu döngü devam etsin.

#1,2,3,4,5

"""enumarate= otomatik index üretici , otomatik counter"""
#ENUMARATE
#bir iteratif nesne içinde gezip elemanlarına birşey yaparken aynı zamanda o elemanların index bilgilerini de takip etmek istediğimizde

students= ["john","mark","venessa","mariam"]

for index,student in enumerate(students):
    print(index,student)

A=[]
B=[]

for index,student in enumerate(students):
    if index%2==0:
        A.append(student)
    else:
        B.append(student)
print(A)
print(B)

#enumarate i anladık.kendi kendine numaralandırıyo index ekliyo.
#o zaman bi uygulama sorusu bakalım.
######################################################################
#UYGULAMA MÜLAKAT SORUSU
#####################################################################
"""divide_students fonksiyonu yazınız.
çift ve tek indekste yer alan öğrencileri başka başka listelere alınız.
FAKAT bu 2 liste tek bir liste olarak return olsun."""

def divide_students(students):
    A=[]
    B=[]
    for index,student in enumerate(students):
        if index%2==0:
            A.append(student)
        else:
            B.append(student)
    print([A, B])
    return[A,B]
divide_students(students)

##alternating fonksiyonunun enumarate ile yazılması.
#hatırlayalım. alternating fonksiyonu girilen string değeri çift indekstekileri büyütür, tek index tekileri küçültür idi.

def alternating(string):
    new_string=""
    for index,harf in enumerate(string):
        if index%2==0:
            new_string += harf.upper()
        else:
            new_string += harf.lower()
    print(new_string)

alternating("merhaba")


#oyş maşallah bana , tek başıma yazdım. :)


######## ZIP NEDİR?
#Birbirinden farklı şekilde olan listeleri 1 liste yapmaya yarar.
#tuple formatında getirir.bu listeleri ve eşleyerek.

ad=["john","mark","venessa","mariam"]
sınıf=["math","geo","history","math"]
age=[23,20,12,28]

list(zip(ad,sınıf,age))
"""Out[15]: 
[('john', 'math', 23),
 ('mark', 'geo', 20),
 ('venessa', 'history', 12),
 ('mariam', 'math', 28)] """


#lambda bir kullan at fonksiyondur.
#yani def ile başlayanlar gibi return le atama yapmadan o an kullanmak için oluşturulur.

def summer(a,b):
    return a+b
#demek yerine
new_sum=lambda a,b: a+b
#şeklinde kullan at fonksiyon oluşturduk.
#lambda da bir fonksiyon tanımlama şeklidir.sıkıntı yok ssjdjhkfjk
new_sum(1,2)
"""asıl kullanım yeri apply map gibi araçlarla , şimdi görücez."""

#map

""" map döngü yazmaktan kurtarır. map e içinde gezebileceği iteratif bi nesen verdiğinde(e.g. liste)
ve bu nesneye uygulamak istediğin fonksiyonu verdiğinde bu işlemi otomatik olarak yapar."""
salaries=[1000,2000,3000,4000,5000]

def new_salary(i):
    return i*20/100+i


for salary in salaries:
    print(new_salary(salary))
#bunun yerine map sana for döngüsü yazmadan verdiğin fonksiyonu uygulamak istediğin iteratif nesneye map ler.
list(map(new_salary,salaries))


list(map(lambda x: x*20/100+x,salaries))

#FILTER
list_store=[1,2,3,4,5,6,7,8,9]
list(filter(lambda x: x%2==0, list_store))

# REDUCE - indirgemek demek. **iteratif tek tek işlem uygulamak için**

from functools import reduce
list_store=[1,2,3,4]
reduce(lambda x,y:x+y,list_store)
#10,1+2=3 3+3=6 6+4=10
