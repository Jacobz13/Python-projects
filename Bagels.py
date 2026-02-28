from random import randint




#FUNCIONANDO 
def bagels(num,guess):
 res=True
 g=str(guess)
 n=str(num)
 count=0
 for i in range(len(str(num))):
   for j in range(len(str(num))):
    if (n[j]==g[i]) :
      res=False

 return res

def fermi(num,guess):
  res=False
  g=str(guess)
  n=str(num)
  count=0
  for i in range(len(str(num))):
    for j in range(len(str(num))):
      if (n[j]==g[i]) and (j==i):
         res=True
         count+=1
         break
      
  #print(count)
  #print(res)
  return res


def pico(num,guess):
  res=False
  g=str(guess)
  n=str(num)
  count=0
  for i in range(len(str(num))):
    for j in range(len(str(num))):
      if (n[j]==g[i]) and (j!=i):
        res=True
        count+=1
  #print(count)
  #print(res)     
  return res

def number():
  advinha=randint(1,999)
  if len(str(advinha))==2:
     advinha="0"+str(advinha)
  elif len(str(advinha))==2:
     advinha="00"+str(advinha)
  return advinha


def menu():
  tries=0
  result=False

  for i in range(10):
    #print("Guess the number")
    print(f"Tentativa nª {i+1}")
    print("----------------------")
    guess=input("Guess the number:")
    print("\n")
    if guess==12345621:
      print("Resposta certa")
      result=True
      continue

    if (result==False) and ((i+1)==10):
      print("You have lost the game")
      break
      


#pico()
#menu()
  

#for i in 100:
# print(guess())
 
#pico(guess(),432)
print(fermi("122","021"))
#pico("123","324")

#Pico    One digit is correct but in the wrong position 
#Fermi   One digit is correct and in the right position
#Bagels  No digit correct


print("TRABALHANDO EM UMA BRUNCH")