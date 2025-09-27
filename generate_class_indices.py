import os
import json

train_dir = "dataset/train"  # <-- change this if your dataset is somewhere else
custom_labels = {}
idx = 0

for plant in os.listdir(train_dir):
    plant_path = os.path.join(train_dir, plant)
    if not os.path.isdir(plant_path):
        continue
    for disease in os.listdir(plant_path):
        disease_path = os.path.join(plant_path, disease)
        if not os.path.isdir(disease_path):
            continue
        custom_labels[idx] = {"plant": plant, "disease": disease}
        idx += 1

with open("class_indices.json", "w") as f:
    json.dump(custom_labels, f, indent=4)

print("class_indices.json generated successfully!")
