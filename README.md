
# Uber Fare Predictor — Deployment (Heroku)

## Run locally
```bash
pip install -r requirements.txt
export MODEL_PATH=rf_model.pkl  # optional (default already rf_model.pkl)
python app.py  # then open http://127.0.0.1:5000
```

## Heroku (via GitHub)
- Push this folder to a GitHub repo
- Create new Heroku app
- Connect to GitHub, enable Auto Deploys
- Set Config Vars if needed: MODEL_PATH=rf_model.pkl
- Deploy Branch
```

Files:
- app.py
- templates/index.html
- requirements.txt
- Procfile
- runtime.txt
- rf_model.pkl (add your trained file)
- preprocessor.pkl (optional, not used because model is a full pipeline)
