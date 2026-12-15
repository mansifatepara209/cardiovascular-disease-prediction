# 🫀 Cardiovascular Disease Prediction System

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit%20App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://cardiovascular-disease-predict.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Decision%20Tree-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

An interactive machine learning web application built with **Streamlit** and **Scikit-Learn** to classify cardiovascular risk from clinical, anthropometric, hemodynamic, and lifestyle parameters using a trained **Decision Tree Classifier**.

🌐 **Live Website:** [https://cardiovascular-disease-predict.streamlit.app/](https://cardiovascular-disease-predict.streamlit.app/)

---

## ✨ Features

* **Live Cloud Deployment:** Accessible directly from any browser via Streamlit Community Cloud without local setup.
* **Responsive Clinical Dashboard:** Clean, mobile-friendly multi-panel UI designed with custom CSS for seamless viewing across desktops, tablets, and phones.
* **Structured Parameter Groups:** Organizes 11 clinical features into four clear sections—Personal Information, Blood Pressure, Health Indicators, and Lifestyle Information.
* **Real-Time ML Inference:** Loads the pre-trained `model_new.pkl` model to generate instant class predictions (`model.predict()`) and probability estimates (`model.predict_proba()`).
* **Input Feature Inspector:** Includes an expandable summary table mapping raw user inputs to the exact encoded feature vector passed into the model.

---

## 🛠️ Tech Stack

* **Frontend & App Framework:** Streamlit, HTML5, CSS3
* **Machine Learning:** Scikit-Learn (Decision Tree Classifier), NumPy
* **Model Training & Exploration:** Jupyter Notebook (`modelTrain2.ipynb`), Pandas
* **Serialization & Hosting:** Python `pickle`, GitHub, Streamlit Community Cloud

---

## 📂 Project Structure

```text
cardiovascular-disease-prediction/
├── app.py                # Main Streamlit web application & responsive custom UI
├── model_new.pkl         # Pre-trained Decision Tree Classifier model
├── modelTrain2.ipynb     # Data preprocessing, training, and model export notebook
├── cardio_train.csv      # Dataset used for training and evaluation
├── requirements.txt      # Python dependencies for deployment
└── README.md             # Project documentation
