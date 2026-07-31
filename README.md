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

---

## Results

Each row shows a model trained on one dataset (or on `all.pkl`, trained on all datasets combined). `split_acc` is the accuracy on a held-out split of that model's own training dataset. The remaining columns show the accuracy of that model when tested against each *other* full dataset — i.e., how well the model generalizes to data it wasn't trained on. All values are percentages, rounded to the nearest tenth.

| Training set | Split acc. | CEAS_08 | Enron | Ling | Nazario | Nigerian_Fraud | SpamAssasin | phishing_email |
|---|---|---|---|---|---|---|---|---|
| CEAS_08.csv | 93.4 | 94.6 | 56.0 | 84.5 | 0.9 | 0.6 | 70.5 | 73.9 |
| Enron.csv | 98.4 | 71.2 | 99.1 | 71.9 | 83.0 | 99.4 | 44.8 | 81.8 |
| Ling.csv | 99.3 | 63.2 | 66.8 | 99.4 | 92.2 | 98.3 | 47.1 | 70.2 |
| Nazario.csv | 100.0 | 56.4 | 46.6 | 15.9 | 100.0 | 100.0 | 29.7 | 52.0 |
| Nigerian_Fraud.csv | 100.0 | 56.4 | 46.6 | 15.9 | 100.0 | 100.0 | 29.7 | 52.0 |
| SpamAssasin.csv | 97.8 | 62.2 | 75.6 | 92.5 | 61.3 | 95.7 | 99.2 | 66.5 |
| phishing_email.csv | 98.0 | 98.3 | 97.4 | 98.3 | 87.3 | 99.2 | 96.9 | 98.8 |
| **all** | 98.0 | 99.2 | 96.5 | 97.5 | 91.5 | 99.0 | 97.8 | 98.8 |


- Models tend to perform very well on their own held-out split, but this performance doesn't always carry over to other datasets. For example, a model trained only on `Nazario.csv` scores a perfect 100% on itself but drops to just 15.9% on `Ling.csv`, suggesting it overfits to patterns specific to that dataset rather than learning generally applicable spam signals.
- `phishing_email.csv` produces the most well-rounded single-dataset model, scoring above 87% on every other dataset, likely because it's a large, diverse dataset covering many kinds of spam.
- `all`, trained on every dataset combined, is the most consistent performer overall, scoring at or above 91.5% across the board. This makes it the recommended default model for general-purpose use, since it isn't overfit to the quirks of any single source.
