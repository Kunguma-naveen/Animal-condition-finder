# Animal Condition Classification Dataset

This project trains a classifier that predicts whether an animal's condition is **Dangerous** based on 5 symptoms.

## Files
- `data.csv` — dataset
- `main.py` — train the model (RandomForest), save `animal_model.pkl` and `label_encoders.pkl`
- `predict.py` — do a single prediction using the saved model
- `requirements.txt` — dependencies

## Setup
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

## Train
```bash
python main.py
```

## Predict
First, see valid choices:
```bash
python predict.py --choices
```
Then run a prediction (example):
```bash
python predict.py --animal "Dog"                           --s1 "Fever" --s2 "Diarrhea" --s3 "Coughing" --s4 "Vomiting" --s5 "Lethargy"
```
