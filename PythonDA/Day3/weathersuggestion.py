weather= input("enter the weather(sunny,rainy,cold): ").lower()
if weather == "sunny":
    print("Wear Sunglasses")
elif weather == "rainy":
    print("Take an Umbrella")
elif weather == "cold":
    print("Wear a Jacket")
else :
    print("I don't know about any other weather condition")