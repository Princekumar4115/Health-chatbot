# Create a simple dataset
import pandas as pd

data = {
    'symptom': ['fever', 'cough', 'headache', 'fatigue', 'sore throat'],
    'disease': ['flu', 'cold', 'migraine', 'anemia', 'cold']
}
df = pd.DataFrame(data)
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Vectorize symptoms
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['symptom'])

# Train model
model = MultinomialNB()
model.fit(X, df['disease'])
import tkinter as tk
from tkinter import messagebox

def predict_disease():
    symptom = entry.get()
    symptom_vector = vectorizer.transform([symptom])
    prediction = model.predict(symptom_vector)[0]

    precautions = {
        'flu': 'Rest, drink fluids, and take paracetamol.',
        'cold': 'Stay warm, drink hot liquids, and rest.',
        'migraine': 'Avoid bright lights, take pain relief.',
        'anemia': 'Eat iron-rich foods and consult a doctor.'
    }

    result = f"Predicted Disease: {prediction}\nPrecaution: {precautions.get(prediction, 'Consult a doctor.')}"
    messagebox.showinfo("HealthBot Result", result)

# GUI setup
root = tk.Tk()
root.title("HealthBot - Symptom Checker")

tk.Label(root, text="Enter your symptom:").pack(pady=10)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

tk.Button(root, text="Check", command=predict_disease).pack(pady=20)
root.mainloop()
