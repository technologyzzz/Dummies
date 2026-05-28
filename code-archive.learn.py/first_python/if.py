indonesia=["corruption","smile","cheat"]
japan=["obidience","pride","tatemae"]
china=["smart","hardwork","superpower"]

culture=input("Enter a culture name: ")

if culture in indonesia:
    print("indonesian")
elif culture in japan:
    print("japanese")
elif culture in china:
    print("chinese")
else :
    print("Based on little knowledge I have I dont know which culture is",culture)