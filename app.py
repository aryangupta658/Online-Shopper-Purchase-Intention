from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("top_10_features.pkl", "rb") as f:
    top_10_features = pickle.load(f)


@app.route("/", methods=["GET", "POST"])
def home():
    prediction_text = None

    form_data = {
        "pagevalues": "",
        "exitrates": "",
        "productrelated_duration": "",
        "productrelated": "",
        "bouncerates": "",
        "administrative_duration": "",
        "administrative": "",
        "month_Nov": "0",
        "traffictype": "",
        "informational_duration": ""
    }

    if request.method == "POST":
        try:
            form_data["pagevalues"] = request.form["pagevalues"]
            form_data["exitrates"] = request.form["exitrates"]
            form_data["productrelated_duration"] = request.form["productrelated_duration"]
            form_data["productrelated"] = request.form["productrelated"]
            form_data["bouncerates"] = request.form["bouncerates"]
            form_data["administrative_duration"] = request.form["administrative_duration"]
            form_data["administrative"] = request.form["administrative"]
            form_data["month_Nov"] = request.form["month_Nov"]
            form_data["traffictype"] = request.form["traffictype"]
            form_data["informational_duration"] = request.form["informational_duration"]

            input_data = pd.DataFrame([[ 
                float(form_data["pagevalues"]),
                float(form_data["exitrates"]),
                float(form_data["productrelated_duration"]),
                float(form_data["productrelated"]),
                float(form_data["bouncerates"]),
                float(form_data["administrative_duration"]),
                float(form_data["administrative"]),
                int(form_data["month_Nov"]),
                float(form_data["traffictype"]),
                float(form_data["informational_duration"])
            ]], columns=top_10_features)

            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0][1]

            if prediction == 1:
                prediction_text = f"Customer is likely to generate Revenue / Purchase ({probability*100:.2f}% confidence)"
            else:
                prediction_text = f"Customer is not likely to generate Revenue / Purchase ({(1-probability)*100:.2f}% confidence)"

        except Exception as e:
            prediction_text = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction_text, form_data=form_data)


if __name__ == "__main__":
    app.run(debug=True)  