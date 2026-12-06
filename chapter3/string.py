# string ek data type h jo kisi name value ko store krta h double quoute ke andar 
name = "Gagan Nagar"

# ab agar hame name ko short karna h to slice ka use karenge slice usko tod kar new string return karta h
# slice me ham jo first index dete h uski value to aati hai but last index dete h uske just ek pehle tak ki aati h  
# shortname = name[0:3]


# # ab agar mujhe iski length nikalni h ki kitni length ka name h mtlb kitne character hai
# length = len(name)

# ab agar mujhe sirf ek character chahiye string mese name se
# character1 = name[0]

# print(name, shortname, length, character1)


# print(name[-4: -1])   #pehle ise smjho positive karlo manually like -4 par positive hai 1, and -1 par h 4
# print(name[1 : 4]) #  same output aayga DONO KA 

# print(name[ : 4])  # mtlb 0index h aagr esa h to 
# print(name[ 0 : ])  # mtlb length index h aagr esa h to 

# print(name[0 : 5 : 2])   
# #mtlb pehle to 0 index se 5 tk slice ho jyga mtlb gagan print hokar aa jyga 5 tk se mtlb h index 4 tk ka character ab kya hoga
# ki jese hi isme 0 : 5 karenge to gagan aayga tbhi isi gagan me process hoga : 2 mtlb isi gagan mese
# ab 2 character skip hokar aaynge mtlb ki character print hone k bad jo character second number par hoga sirf vhi print hoga 
# jese gagan me pehle "g" aayga and then hm chle count karne to second me vapis "g" aayga and then "n" to print hoga 
# "ggn"


# print(len(name))  # length nikalne k liye

# print(name.endswith("gar"))   # character check karne k liye end isse match karta h kya 
# print(name.startswith("Ga"))   # character check karne k liye end isse match karta h kya 

# print(name.capitalize())  #first letter capital karne k liye

# print(name.lower())
# print(name.upper())

# print(name.count("a"))

# print(name.find("G"))   # index find hoga jo pehle milega

# print(name.replace("Nagar", "choudhary"))  # yha Gagan Choudhary aayga 
# print(name)     #yh Gagan Nagar hi aayga kyuki string immutablee h ham direct update nhi sakte h main value ko 