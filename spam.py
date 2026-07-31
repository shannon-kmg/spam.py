#!/bin/python3
import numpy as np
import pandas as pd
import joblib
import argparse
import sys
from sklearn.naive_bayes import MultinomialNB
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

DEFAULT_MODEL_PATH="models/default.pkl"

class SpamPredictor:
    def __init__(self):
        self.model = None
        self._body_vectors = None
        self.vectorizer = CountVectorizer(min_df=1)
        self.bodies = pd.DataFrame()
        self.labels = pd.DataFrame()

    def load_dataset(self, path):
        raw_data = pd.read_csv(path).dropna()
        self.bodies = pd.concat(
            [self.bodies, raw_data["body"]]
        )
        self.labels = pd.concat([self.labels, raw_data["label"]])

    def get_body_vectors(self):
        if len(self.bodies) < 1:
            raise Exception("Cannot vectorize bodies: No data loaded!")

        if self._body_vectors is None:
            self._body_vectors = self.vectorizer.fit_transform(self.bodies["body"])

        return self._body_vectors

    def test_acc_self(self):
        X_train, X_test, y_train, y_test = train_test_split(
            self.get_body_vectors(), self.labels["label"], test_size=0.2
        )

        model = MultinomialNB()
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)
        return accuracy_score(y_test, y_pred)

    def test_acc_csv(self, path):
        raw_data = pd.read_csv(path).dropna()
        X_test = self.vectorizer.transform(raw_data["body"])
        y_test = raw_data["label"]
        y_pred = self.get_model().predict(X_test)
        return accuracy_score(y_test, y_pred)

    def _fit_model(self):
        model = MultinomialNB()
        model.fit(self.get_body_vectors(), self.labels["label"])
        return model
    
    def get_model(self):
        if self.model is None:
            self.model = self._fit_model()
        return self.model


    def classify(self, text):
        input_text_vector = self.vectorizer.transform([text])
        return bool(self.get_model().predict(input_text_vector)[0])


def do_eval_file(model_path, eval_file):
    predictor = None
    if model_path is not None:
        predictor = joblib.load(model_path)
    else:
        predictor = joblib.load(DEFAULT_MODEL_PATH)

    print(predictor.test_acc_csv(eval_file))

def do_self_test(model_path):
    predictor = None
    if model_path is not None:
        predictor = joblib.load(model_path)
    else:
        predictor = joblib.load(DEFAULT_MODEL_PATH)

    print(predictor.test_acc_self())

def do_classify(model_path):
    predictor = None
    if model_path is not None:
        predictor = joblib.load(model_path)
    else:
        predictor = joblib.load(DEFAULT_MODEL_PATH)

    text = sys.stdin.read()
    result = predictor.classify(text)
    if result:
        print("Spam: True")
        return 0
    else:
        print("Spam: False")
        return 1

def do_train(input_files, output_path):
    predictor = SpamPredictor()
    for path in input_files:
        print(f"Loading '{path}'")
        predictor.load_dataset(path)
    print("Fitting model")
    predictor._fit_model()

    print(f"Writing model to '{output_path}'")
    joblib.dump(predictor, output_path)

parser = argparse.ArgumentParser(
                    prog='spam.py',
                    description='Classify a message a spam or not',
)
parser.add_argument('--train', action='store_true')
parser.add_argument('-s', '--self-test', action='store_true')
parser.add_argument('-e', '--eval-file')
parser.add_argument('-i', '--input-files', nargs='+')
parser.add_argument('-o', '--output-path')
parser.add_argument('-m', '--model-path')

args = parser.parse_args()


if args.train and args.input_files is not None and args.output_path is not None:
    exit(do_train(args.input_files, args.output_path))
elif args.train:
    print("Error: --train must be called with input and output paths.")
    exit()

if args.self_test:
    exit(do_self_test(args.model_path))

if args.eval_file:
    exit(do_eval_file(args.model_path, args.eval_file))

exit(do_classify(args.model_path))

