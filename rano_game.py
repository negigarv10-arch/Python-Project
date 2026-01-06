import random
num=random.randint(1,10)
tries=0
while True:
    guess=int(input("tell yott fomo random bois no "))
    if num==guess:
     tries+=1
     print("u won champ with itna tries",tries)
     break
    elif num<guess:
     print("no is less")
     tries+=1
    elif num>guess:
      print("great")
      tries+=1
    else:
      print("no warries next time u can")
      tries+=1




