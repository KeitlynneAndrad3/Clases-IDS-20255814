numero=int(input())

# par proximo
if numero % 2 == 0:
    par= numero + 2
else:
    par= numero + 1

#impar anterior    
if numero % 2 !=0:
    impar= numero - 2
else:
    impar= numero - 1
    
print(par)
print(impar)