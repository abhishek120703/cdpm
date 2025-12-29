import os
import cv2
import numpy as np

IMG_SIZE = 224
DATASET_PATH = r"D:\Project D\dataset\plantvillage dataset\color"


def load_dataset():
    data = []
    labels = []

    class_names = sorted(os.listdir(DATASET_PATH))
    print("Total classes found:", len(class_names))
    print("Starting dataset loading...")

    for label, class_name in enumerate(class_names):
        class_path = os.path.join(DATASET_PATH, class_name)

        if not os.path.isdir(class_path):
            continue

        print(f"Processing [{label + 1}/{len(class_names)}]: {class_name}")

        for img_name in os.listdir(class_path):
            img_path = os.path.join(class_path, img_name)

            try:
                img = cv2.imread(img_path)
                img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
                img = img / 255.0

                data.append(img)
                labels.append(label)
            except:
                pass

    print("Dataset loading completed")
    return np.array(data), np.array(labels), class_names
