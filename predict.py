import joblib

model = joblib.load("disease_model.pkl")

print("Enter Patient Details")

preg = int(input("Pregnancies: "))
glucose = float(input("Glucose: "))
bp = float(input("Blood Pressure: "))
skin = float(input("Skin Thickness: "))
insulin = float(input("Insulin: "))
bmi = float(input("BMI: "))
dpf = float(input("Diabetes Pedigree Function: "))
age = int(input("Age: "))

prediction = model.predict([[preg, glucose, bp, skin, insulin, bmi, dpf, age]])

if prediction[0] == 1:
    print("Disease Detected")
else:
    print("No Disease")