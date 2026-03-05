from django.shortcuts import render
import pickle
import os

# Load trained model
model_path = os.path.join(os.path.dirname(__file__), "model.pkl")
model = pickle.load(open(model_path, "rb"))

def predict(request):

    prediction = None
    error = None
    submitted = False

    if request.method == "POST":

        submitted = True

        screen_time = float(request.POST.get("screen_time"))

        # restrict screen time input
        if screen_time < 0 or screen_time > 10:
            error = "Screen time must be between 0 and 10 hours."

        else:
            prediction = round(model.predict([[screen_time]])[0], 2)

            # ensure prediction stays between 0 and 100
            prediction = max(0, min(prediction, 100))

    return render(request, "index.html", {
        "prediction": prediction,
        "error": error,
        "submitted": submitted
    })