# 🛰️ Cloudburst Mission Control
### AI-Based Cloudburst Early Warning System

An interactive machine learning application designed to assess potential cloudburst threats using atmospheric parameters such as humidity, temperature, atmospheric pressure, wind speed, and cloud cover.

Cloudburst Mission Control uses a pre-trained machine learning classification model to analyze atmospheric conditions and generate a cloudburst risk assessment through an interactive Streamlit dashboard.

## 🌩️ Project Overview

Cloudbursts are intense rainfall events that can cause flash floods, infrastructure damage, and significant disruption. Identifying potentially hazardous atmospheric conditions is an important step towards improving early warning and preparedness systems.

**Cloudburst Mission Control** demonstrates how machine learning can be used to evaluate atmospheric input parameters and estimate cloudburst risk.

The application provides an interactive dashboard where users can adjust environmental conditions and immediately view the model's predicted risk category and probability score.

## ✨ Key Features

- **Interactive Atmospheric Controls:** Adjust humidity, temperature, atmospheric pressure, wind speed, and cloud cover using dashboard sliders.
- **Machine Learning Predictions:** Uses a pre-trained Scikit-learn classification model to assess atmospheric conditions.
- **Risk Classification:** Categorizes predictions into three risk levels:
  - 🟢 SAFE
  - 🟠 MODERATE RISK
  - 🔴 HIGH RISK
- **Probability Index:** Displays the model-generated probability score for cloudburst risk.
- **Dynamic Dashboard:** Updates the risk assessment based on user-provided atmospheric conditions.
- **Mission Control Interface:** Features a dark-themed dashboard with neon-inspired visual elements.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web dashboard |
| Scikit-learn | Machine learning predictions |
| NumPy | Numerical computations and input preprocessing |
| Pickle | Loading the pre-trained ML model |

## 🧠 How It Works

The application follows a simple machine learning prediction pipeline:

1. **Atmospheric Data Input:** Users provide five atmospheric parameters through interactive sliders.
2. **Data Preprocessing:** Input values are normalized to match the feature representation expected by the trained model.
3. **Model Inference:** The pre-trained classification model (`model.pkl`) processes the normalized inputs.
4. **Probability Estimation:** The model generates a probability score using `predict_proba()`.
5. **Risk Assessment:** The probability is mapped to one of three risk categories.

### Risk Classification Logic

| Probability | Risk Level |
|---|---|
| Below 0.40 | 🟢 SAFE |
| 0.40 – 0.70 | 🟠 MODERATE RISK |
| Above 0.70 | 🔴 HIGH RISK |

## 🏗️ Project Structure

```text
cloudburst_mission_control/
│
├── app.py             # Streamlit application
├── model.pkl          # Pre-trained ML model
├── requirements.txt   # Project dependencies
└── README.md          # Project documentation
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Harshithaa-R/cloudburst_mission_control.git
```

### 2. Navigate to the project directory

```bash
cd cloudburst_mission_control
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 📊 Input Parameters

The application considers five atmospheric parameters:

| Parameter | Input Range | Default Value |
|---|---:|---:|
| Humidity | 0–100% | 70% |
| Temperature | -10–50°C | 25°C |
| Atmospheric Pressure | 900–1100 hPa | 1000 hPa |
| Wind Speed | 0–40 m/s | 5 m/s |
| Cloud Cover | 0–100% | 80% |

## 🚀 Future Enhancements

Potential improvements to extend the project include:

- Integration with live meteorological APIs for real-time atmospheric data.
- Incorporation of historical weather datasets for improved model training and evaluation.
- Geographic visualization of potentially vulnerable regions.
- Automated alerts and notifications for high-risk predictions.
- Integration with cloud infrastructure for scalable deployment.
- Improved model evaluation using precision, recall, F1-score, and ROC-AUC.

## ⚠️ Disclaimer

This project is an educational machine learning prototype. Its predictions are based on the pre-trained model and user-provided atmospheric inputs. It does not currently consume live meteorological observations or provide operational weather forecasts.

The predictions should not be used as a substitute for official meteorological warnings or emergency response systems.

## 👩‍💻 Author

**Harshithaa**

GitHub: [@Harshithaa-R](https://github.com/Harshithaa-R)

---

⭐ If you find this project interesting, consider giving the repository a star!
