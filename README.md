# T2-HYDRO

T2-HYDRO is a modular climate intelligence project that predicts drought risk, produces short-term forecasts, and explains model outputs. It is designed as a scaffold for research and lightweight production demos — combining a Flask backend, Streamlit frontend, and an LSTM-based transfer-learning model with explainability support (SHAP-like).

**Repository layout**

- `backend/` — Flask API and services
	- `app.py` — Flask application factory and `/health` endpoint
	- `wsgi.py` — WSGI entry for `gunicorn`
	- `routes/` — API blueprints: `/predict`, `/forecast`, `/explain`
	- `services/` — prediction, forecasting and explainability logic (synthetic outputs in scaffold)
	- `Dockerfile`, `requirements.txt`
- `frontend/` — Streamlit app and pages
	- `streamlit_app.py` — Streamlit router and app entry
	- `pages/` — `dashboard.py`, `prediction.py`, `forecasting.py`, `explainability.py`, `model_analysis.py`
	- `Dockerfile`, `requirements.txt`
- `T2_Hydro_f.ipynb` — pipeline notebook with data, feature engineering, model training, SHAP, and dashboard plotting
- `render.yaml` — Render service definitions (optional)

High-level architecture
-----------------------

 (User / Frontend) ---> Streamlit (frontend/) ---> HTTP ---> Flask API (backend/) ---> Model services

Key components:
- Frontend: interactive UI to request predictions, forecasts and explanations; displays charts and metrics.
- Backend: exposes three main endpoints:
	- `POST /predict` — accepts `{"features": {...}}`, returns drought probability, severity and confidence.
	- `POST /forecast` — accepts `{"horizon": N, "base": float}` and returns a probability series.
	- `POST /explain` — accepts `{"features": {...}}`, returns local feature contributions.
- Notebook: complete pipeline for data download (NASA POWER fallback), feature engineering (`spi`, NDVI/NDWI proxies), model training (LSTM + fusion), SHAP explainability, and saved dashboard image.

Models & explainability
------------------------
- Model: `T2HydroModel` — spatial encoder + temporal LSTM encoder + attention fusion + sigmoid head producing a drought risk score (0-1). Transfer learning strategy: train on source region (California) then fine-tune on target (India).
- Training metrics: RMSE, MAE, R²; classification metrics (precision/recall/F1) can be computed after thresholding.
- Explainability: SHAP-style contribution computation is available in the notebook; backend returns synthetic SHAP-like contributions in the scaffold.

Data & features
---------------
- Primary inputs: monthly climate features: `precip`, `temp`, `humidity`, `wind`, `solar`.
- Derived features: `spi` (short-term precipitation index), `ndvi` proxy, `ndwi` proxy, and `drought_risk` label (computed from a weighted rule).
- Expected CSV format for custom data: columns `date, year, month, precip, temp, humidity, wind, solar` (monthly rows). See `T2_Hydro_f.ipynb` for preprocessing details and `CFG` constants (sequence length = 12 by default).

How to run locally
-------------------

1) Backend

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate      # Windows
pip install -r requirements.txt
python app.py
```

The backend will listen on port `5000` by default and expose `/health`, `/predict`, `/forecast`, `/explain`.

2) Frontend (local)

```bash
cd frontend
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Frontend details
----------------

The frontend is a Streamlit app split into multiple pages and small UI components. It is designed to be lightweight and to call the backend APIs for predictions, forecasts and explanations.

- Pages:
	- `dashboard.py` — home overview, backend health, quick prediction, forecast plots, and local explainability visualizations.
	- `prediction.py` — detailed single-point prediction UI and form inputs for feature values.
	- `forecasting.py` — controls for requesting multi-step probability forecasts and plotting the results.
	- `explainability.py` — send a feature vector and display returned local contributions (SHAP-like) as a bar chart and table.
	- `model_analysis.py` — placeholder for comparison charts and aggregated metrics (RMSE/MAE/R²).

- Components:
	- `frontend/components/cards.py` — small summary cards and metric widgets.
	- `frontend/components/charts.py` — shared chart helpers using Plotly.
	- `frontend/components/gauges.py` — simple gauge visuals.
	- `frontend/components/sidebar.py` — common sidebar controls and links.

- Environment variables (important):
	- `BACKEND_URL` — base URL for the backend API (e.g. `https://t2-hydro-backend.onrender.com`). Locally the frontend falls back to `http://localhost:5000` when `BACKEND_URL` is not set.
	- `PYTHONUNBUFFERED=1` is recommended for Dockerised logs.

- Streamlit / Render start command (recommended):

```bash
streamlit run streamlit_app.py --server.port $PORT --server.headless true
```

- Health checks & readiness:
	- Streamlit does not provide a dedicated `/health` endpoint by default. When deploying to Render, set the service health check path to `/` or create a small endpoint in the backend and use that as the health check target for the frontend if needed.

- Local development tips:
	- Run the backend first (`python app.py`) then start Streamlit; the pages use `BACKEND_URL` so set it to `http://localhost:5000` when testing.
	- Use the sample buttons on `dashboard` to exercise the backend endpoints without providing your own data.

3) Using Docker / Render

- Each service has a `Dockerfile`. Render can deploy both services using `render.yaml` or via the Render UI. Ensure the frontend `BACKEND_URL` env var points to your backend service URL.

Example API use
---------------

- Sample prediction request (JSON):

```json
{
	"features": {"precip": 12.3, "temp": 24.1, "soil_moisture": 0.22}
}
```

- Forecast request:

```json
{
	"horizon": 12,
	"base": 0.25
}
```

Design decisions & extension points
-----------------------------------
- The repository intentionally separates frontend and backend for independent scaling and deployment.
- The backend currently returns synthetic placeholders so the app is immediately interactive; replace `services/*` with real model-loading code and persisted artifacts to serve trained models.
- To accept user datasets and retrain models, add an upload endpoint in the backend and a Streamlit upload UI (recommended next step).

Contact & next steps
--------------------
- To reproduce the notebook pipeline and generate real model artifacts, run `T2_Hydro_f.ipynb` in an environment with `torch` and `shap` installed.
- If you want, I can:
	- Add a CSV upload UI in the frontend and a backend endpoint to accept datasets and trigger training.
	- Add an API endpoint to serve the saved `dashboard.png` and model metrics.
	- Create a simple CI deploy workflow or Render step-by-step UI values.

---

Feel free to ask which next feature you'd like me to implement and I'll add it to the plan.

