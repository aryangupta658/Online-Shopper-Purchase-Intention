# 🛒 Online Shopper Purchase Intention Prediction

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Classification-brightgreen)
![Vercel](https://img.shields.io/badge/Deployed%20on-Vercel-black)
![Status](https://img.shields.io/badge/Project-Live-success)

---

## 📌 Project Overview

**Online Shopper Purchase Intention Prediction** is a Flask-based machine learning web application that predicts whether an online shopper is likely to make a purchase or not based on browsing behavior, session activity, page interaction, traffic type, and other e-commerce website features.

This project helps understand how user behavior on an online shopping website can be used to predict purchase intention. The system takes selected important input features from a user session and gives an instant prediction through a clean and professional web dashboard.

---

## 🌐 Live Demo

🔗 **Live Project:**  
[https://online-shopper-purchase-intention.vercel.app/](https://online-shopper-purchase-intention.vercel.app/)

---

## ✨ Features

✅ Flask-based machine learning web application  
✅ Predicts online shopper purchase intention  
✅ Uses selected top 10 important features  
✅ Clean and professional user interface  
✅ Instant prediction result  
✅ Shows purchase and non-purchase results clearly  
✅ User-friendly dashboard layout  
✅ Model integrated using Pickle  
✅ Deployed successfully on Vercel  
✅ Complete GitHub project structure

---

## 🧠 Machine Learning Model

This project uses a trained machine learning classification model to predict whether an online shopper is likely to complete a purchase.

The model was trained using important features selected from an online shopping behavior dataset. These features represent user activity, browsing behavior, website interaction, and traffic-related information.

---

## 📥 Input Features

The dashboard takes the following input features:

| Feature                 | Description                                        |
| ----------------------- | -------------------------------------------------- |
| PageValues              | Average value of pages visited by the user         |
| ExitRates               | Percentage of exits from visited pages             |
| ProductRelated_Duration | Time spent on product-related pages                |
| ProductRelated          | Number of product-related pages visited            |
| BounceRates             | Percentage of users leaving after viewing one page |
| Administrative_Duration | Time spent on administrative pages                 |
| Administrative          | Number of administrative pages visited             |
| Month_Nov               | Whether the session occurred in November           |
| TrafficType             | Type of traffic source                             |
| Informational_Duration  | Time spent on informational pages                  |

---

## 📤 Output

The system predicts one of the following results:

✅ **The shopper is likely to make a purchase**  
❌ **The shopper is not likely to make a purchase**

---

## 🛠️ Tech Stack

| Technology   | Purpose                                |
| ------------ | -------------------------------------- |
| Python       | Programming language                   |
| Flask        | Backend web framework                  |
| HTML         | Web page structure                     |
| CSS          | Styling and layout                     |
| Pandas       | Data handling                          |
| NumPy        | Numerical operations                   |
| Scikit-learn | Machine learning model                 |
| Pickle       | Saving and loading trained model       |
| GitHub       | Version control and repository hosting |
| Vercel       | Project deployment                     |

---

## 📁 Project Structure

```bash
online-shopper-purchase-intention/
│
├── screenshots/
│   ├── home-page.png.png
│   ├── purchase-result.png.png
│   └── non-purchase-result.png.png
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── model.pkl
├── top_10_features.pkl
├── purchase.csv
├── puchase_intention.ipynb
├── requirements.txt
├── vercel.json
├── Procfile
├── .gitignore
└── README.md
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home Page](screenshots/home-page.png.png)

---

### ✅ Purchase Prediction Result

![Purchase Prediction](screenshots/purchase-result.png.png)

---

### ❌ Non-Purchase Prediction Result

![Non Purchase Prediction](screenshots/non-purchase-result.png.png)

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aryanheree/online-shopper-purchase-intention.git
```

### 2️⃣ Move into the Project Folder

```bash
cd online-shopper-purchase-intention
```

### 3️⃣ Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4️⃣ Activate the Virtual Environment

For Linux / Mac:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Flask Application

```bash
python app.py
```

### 7️⃣ Open in Browser

```bash
http://127.0.0.1:5000/
```

---

## 📦 Requirements

The project uses the following Python libraries:

```txt
Flask==3.0.3
numpy==1.26.4
pandas==2.2.2
scikit-learn==1.4.2
gunicorn==22.0.0
```

---

## 🚀 Deployment

This project is deployed using **Vercel**.

### Important Deployment Files

```bash
app.py
model.pkl
top_10_features.pkl
requirements.txt
vercel.json
templates/
static/
```

### vercel.json

```json
{
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/app.py"
    }
  ]
}
```

---

## 🧪 Example Test Values

You can test the application using sample values like:

```txt
PageValues: 10.5
ExitRates: 0.02
ProductRelated_Duration: 1200
ProductRelated: 20
BounceRates: 0.01
Administrative_Duration: 150
Administrative: 3
Month_Nov: 1
TrafficType: 2
Informational_Duration: 50
```

The model will predict whether the shopper is likely or not likely to make a purchase.

---

## 📊 Project Workflow

```bash
1. Load online shopper purchase dataset
2. Perform data preprocessing
3. Handle numerical and categorical features
4. Train machine learning models
5. Select top 10 important features
6. Save trained model using Pickle
7. Save selected features using Pickle
8. Build Flask web application
9. Connect model with frontend form
10. Test prediction results
11. Deploy project on Vercel
12. Push complete project to GitHub
```

---

## 🔮 Future Improvements

🚀 Add more advanced machine learning models  
🚀 Add model accuracy and performance section  
🚀 Add charts for customer behavior analysis  
🚀 Add database support for storing predictions  
🚀 Add admin dashboard for analytics  
🚀 Improve UI with e-commerce themed visuals  
🚀 Add customer segmentation feature  
🚀 Add downloadable prediction report

---

## ⚠️ Disclaimer

This project is created for **educational and learning purposes only**.

The prediction result is based on machine learning patterns from data and should not be considered a guaranteed business decision.

---

## 👨‍💻 Author

**Aryan Gupta**

GitHub: [aryanheree](https://github.com/aryanheree)

---

## 📌 Project Status

✅ Project Completed  
✅ Machine Learning Model Trained  
✅ Top Features Selected  
✅ Flask Dashboard Created  
✅ Model Integrated Successfully  
✅ Screenshots Added  
✅ GitHub Repository Created  
✅ Successfully Deployed on Vercel

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---
