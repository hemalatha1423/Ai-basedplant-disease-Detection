import os
import json
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.callbacks import ModelCheckpoint

# Paths
DATASET_PATH = r"C:\Users\hemal\Downloads\OneDrive\Desktop\miniproject\miniproject\dataset\train"
MODEL_SAVE_PATH = "plant_disease_model.h5"
CLASS_INDEX_PATH = "class_indices.json"

# Image parameters
IMG_HEIGHT, IMG_WIDTH = 128, 128
BATCH_SIZE = 32

# Data generator
train_datagen = ImageDataGenerator(
    rescale=1./255,
    validation_split=0.2
)

train_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=(IMG_HEIGHT, IMG_WIDTH),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='training',
    shuffle=True
)

validation_generator = train_datagen.flow_from_directory(
    DATASET_PATH,
    target_size=(IMG_HEIGHT, IMG_WIDTH),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation',
    shuffle=False
)

# CNN Model
model = Sequential([
    Conv2D(32, (3,3), activation='relu', input_shape=(IMG_HEIGHT, IMG_WIDTH, 3)),
    MaxPooling2D(2,2),
    Conv2D(64, (3,3), activation='relu'),
    MaxPooling2D(2,2),
    Conv2D(128, (3,3), activation='relu'),
    MaxPooling2D(2,2),
    Flatten(),
    Dense(128, activation='relu'),
    Dropout(0.5),
    Dense(len(train_generator.class_indices), activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Save best model
checkpoint = ModelCheckpoint(MODEL_SAVE_PATH, monitor='val_accuracy', save_best_only=True, verbose=1)

# Train
model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=,
    callbacks=[checkpoint]
)

# Save class indices with plant + disease mapping
custom_labels = {}
for class_name, idx in train_generator.class_indices.items():
    # class_name example: "Apple Scab"
    if " " in class_name:
        plant, disease = class_name.split(" ", 1)
    else:
        plant, disease = "Unknown", class_name
    custom_labels[idx] = {"plant": plant, "disease": disease}

with open(CLASS_INDEX_PATH, "w") as f:
    json.dump(custom_labels, f)

print("Training complete and class indices saved!")
