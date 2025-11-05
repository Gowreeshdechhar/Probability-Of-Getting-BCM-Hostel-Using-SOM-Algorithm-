import numpy as np
from sklearn.preprocessing import LabelEncoder
from minisom import MiniSom
import joblib
import os

class SOMModel:
    def __init__(self):
        self.encoder = LabelEncoder()
        self.som = None

    def train(self, df):
        # Encode categorical column (Caste)
        df['Caste'] = self.encoder.fit_transform(df['Caste'])

        X = df[['Caste', 'Family_Income', 'Distance_km', 'CGPA']].values

        # Initialize and train SOM
        self.som = MiniSom(x=3, y=3, input_len=4, sigma=1.0, learning_rate=0.5)
        self.som.random_weights_init(X)
        self.som.train_random(X, 500)

        return self.som

    def predict_cluster(self, student):
        x = np.array([
            student['Caste'],
            student['Family_Income'],
            student['Distance_km'],
            student['CGPA']
        ])
        return self.som.winner(x)

    def save(self, model_dir):
        os.makedirs(model_dir, exist_ok=True)
        joblib.dump(self.som, os.path.join(model_dir, "som_model.pkl"))
        joblib.dump(self.encoder, os.path.join(model_dir, "encoder.pkl"))

    def load(self, model_dir):
        self.som = joblib.load(os.path.join(model_dir, "som_model.pkl"))
        self.encoder = joblib.load(os.path.join(model_dir, "encoder.pkl"))
