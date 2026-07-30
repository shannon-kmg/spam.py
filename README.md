# spam.py

Classifies messages as spam or not spam.

The program has two modes: **training** and **classification**.

## How it works

`spam.py` uses a **Multinomial Naive Bayes** classifier (via scikit-learn) to distinguish spam from non-spam messages.

Message bodies are converted into word-count vectors using a `CountVectorizer` (bag-of-words). During training, the classifier learns the probability of spam vs. non-spam given the words present in a message, based on how often each word appears in spam vs. non-spam messages across the training data. During classification, the same vectorizer is applied to the input text, and the trained model predicts the most likely label based on those learned probabilities.

---

## Training

Trains a model based on input CSV files and outputs the trained model in `.pkl` format.

```
spam.py --train -i <input files> -o <model output>
```

**Example:**

```
spam.py --train -i datasets/Enron.csv -o models/enron.pkl
```

The resulting model can then be passed to the `-m` option during classification instead of the default model.

**Input format:** Each training CSV must contain:

- a `body` column — the text of the message
- a `label` column — `1` if the message is spam, `0` if it is not

**Datasets:** The `datasets` folder contains data from the [Phishing Email Dataset](https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset) on Kaggle.

---

## Classification

Classifies text using a trained model. A default model is provided, so training is not required to get started.

```
spam.py -m <model path>
```

- `-m` — path to a trained model (optional). If omitted, the default model is used.

In classification mode, the program reads text from standard input and outputs either:

```
Spam: True
```

or

```
Spam: False
```

depending on whether the model detects that the message may be spam.

> **Note:** If spam is detected, the program exits with a non-zero exit code.

---

## Options Summary

| Flag | Description | Required |
|------|-------------|----------|
| `--train` | Enables training mode | No (classification is default) |
| `-i` | Input CSV file(s) for training | Yes, in training mode |
| `-o` | Output path for the trained model | Yes, in training mode |
| `-m` | Path to a trained model to use for classification | No — defaults to the built-in model |
