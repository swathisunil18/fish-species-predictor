import joblib

model = joblib.load("fish_model.pkl")

we = float(input("Enter the Weight: "))
l1 = float(input("Enter the Length1 : "))
l2 = float(input("Enter the Length2 : "))     
l3 = float(input("Enter the Length3 : "))
he = float(input("Enter the Height: "))
wi = float(input("Enter the Width: "))


res = model.predict([[we, l1, l2, l3, he, wi]])

if res[0]==0:
    print("Species is Bream")
elif res[0]==1:
    print("Species is Roach")
elif res[0]==2:
    print("Species is Whitefish")
elif res[0]==3:
    print("Species is Parkki")
elif res[0]==4:
    print("Species is Perch")
elif res[0]==5:
    print("Species is Pike")
elif res[0]==6:
    print("Species is Smelt")

#Bream,242,23.2,25.4,30,11.52,4.02
