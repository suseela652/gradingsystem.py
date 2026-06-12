name=input("enter student name")
maths=float(input("enter maths marks"))
science=float(input("enter science marks"))
telugu=float(input("enter telugu marks"))
english=float(input("enter english marks"))
hindi=float(input("enter hindi marks"))
social=float(input("enter social marks"))
if maths<35 or science<35 or telugu<35 or english<35 or hindi<35 or social<35:
 print("result fail:")
else:
 total=maths+science+telugu+english+hindi+social
percentage=(total/600)*100
if percentage>=90:
    print("A+grade")
elif percentage>=80:
 print("A grade")
elif percentage>=70:
 print("B+ grade")
elif percentage>=60:
 print("B grade")
elif percentage>=50:
        print("C grade") 
else:
 print(" D grade")
 print("percentage is:",percentage)
 print("result:pass")