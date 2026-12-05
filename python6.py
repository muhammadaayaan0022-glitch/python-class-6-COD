print("Smart School Day Planner")
print("Answer 1 quick question and i will plan your day")

day=input("What day is it? (Monday to Sunday): ").strip().capitalize()
weather=input("What is the weather? (Sunny / rainy / cloudy ): ").strip().lower()
homework=input("Is your homework done? (Yes/No): ").strip().lower()
print()
print(f"====Your Plan for {day} ====")
print("-"*45)
if day in("Saturday","Sunday"):
    print("Day type : Weekend -- enjoy your free time : ")
elif day =="Monday":
    print("Day type : First day of your week. Pack your weekly planner")
elif day =="Friday":
    print("Day type: Last day today . Return library today")
elif day in ("Tuesday","Wednesday","Thursday"):
    print("Day type: Regular day of School . Stay focused !!! ")
else:
    print("Day do not recognised")

if weather == "Rainy"and homework=="yes":
    print("After school- Head to the Park- great weather and homework is done! ")

if weather == "rainy" or weather == "cloudy":
    print("Weather tip - Pack your umbrella - it may get wet outside")

if not (homework=="yes"):
    print("homework : not done yet ,Finish it before going out")

if weather == "rainy" and not (homework=="yes"):
    print("Best plan : stay in , finish homework than watch your favourite show")
elif weather=="Sunny" and homework=="yes" and not (day in ("Saturday","Sunday")):
    print("Best plan : All set for a great school day you are prepared! ")
elif day in ("Saturday","Sunday") and weather=="Sunny":
    print("Best plan - perfect weekend weather - head outside and have fun!! ")
else:
    print("Best plan - Take it one step at a time - you have got this!")

print()
print("Plan complete! Have a wonderful day")


