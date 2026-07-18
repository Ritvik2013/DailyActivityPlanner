Temperature=int(input("what's the temperature today in celsius?"))

if Temperature >=20:
    activity="Go play outside"
    print("It's hot outside, wear light clothes")
    print(activity,"with some friends or by yourself")
else:
    activity="Stay indoors"
    print("It's cold outside wear something warm or stay indoors")
    print(activity,"by playing, reading, or entertaining yourself insde your house")

Rainning=str(input("Is it raining outside?"))

if Rainning=="yes":
    item="yes"
    print("It's rainning outside, get an umbrellaor stay indoors")
else:
    item="No need for an umbrella"
Homework=int(input("how long time are you going to take to do your homework?"))

if Homework>=1:
    Home_work="yes"
    print("You have homework to do, do your homework first")
else:
    Home_work="no"
    print("No homework,yay!")

FreeTime=str(input("Do you have free time?"))

if FreeTime=="no":
    print("You dont have free time to do the activities I told you to do, Finish you work")

print("Here is your daily activity planner")

print("Temperature:",Temperature)
print("The activity you should do:",activity)
print("Rainning:",Rainning)
print("Umbrella needed:",item)
print("Homework time:",Homework)
print("Do you you need to do homework:",Home_work)
print("Do you have free time?",FreeTime)