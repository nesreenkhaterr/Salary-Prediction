# Salary Prediction

A machine learning project that predicts salary based on age, years of experience, education level, job title, country and seniority, with a Streamlit web app.

![App screenshot](Streamlit.png)

## Dataset

[Salary by Job Title and Country](https://www.kaggle.com/datasets/amirmahdiabbootalebi/salary-by-job-title-and-country) from Kaggle.

## Workflow

- Data cleaning and exploratory analysis
- Encoding and scaling
- Models: Linear Regression, Random Forest, and a tuned Random Forest (GridSearchCV)
- Evaluation: MAE, MSE, RMSE and R²

## Project Structure

| File | Description |
|------|-------------|
| `Salary_Prediction.ipynb` | Analysis and model training |
| `Salary.csv` | Dataset |
| `app.py` | Streamlit app |
| `model/` | Saved model and prediction code |
| `requirements.txt` | Dependencies |

## How to Run

```bash
git clone https://github.com/nesreenkhaterr/Salary-Prediction.git
cd Salary-Prediction
pip install -r requirements.txt
streamlit run app.py
```
