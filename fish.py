import pandas as pd
import sklearn.neighbors as knn
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder
import joblib


mydata = pd.read_csv("fish.csv")


le = LabelEncoder()
mydata["Species"] = le.fit_transform(mydata[["Species"]])

print(le.fit_transform(mydata[["Species"]]))
x = mydata[["Weight","Length1","Length2","Length3","Height","Width"]]
y = mydata["Species"]


x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)

model = knn.KNeighborsClassifier(n_neighbors=2)
model.fit(x_train, y_train)


y_pred = model.predict(x_test)
print("Accuracy score =", accuracy_score(y_test, y_pred))
print("Accuracy score in percentage =", round(accuracy_score(y_test, y_pred) * 100, 2), "%")


joblib.dump(model, "fish_model.pkl")
print("Model trained and saved as fish_model.pkl")
