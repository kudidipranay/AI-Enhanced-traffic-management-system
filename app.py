from flask import Flask, render_template, request

app = Flask(__name__)

# Mock features for traffic prediction module
FEATURES = [
    'traffic_volume',
    'average_speed',
    'number_of_vehicles',
    'time_of_day',
    'weather_condition',
    'road_type'
]

@app.route('/', methods=['GET', 'POST'])
def index():
    error_message = None
    result = None
    
    if request.method == 'POST':
        try:
            # Gather inputs
            inputs = {feature: request.form.get(feature) for feature in FEATURES}
            
            # Simple mock prediction logic
            vol = int(inputs.get('traffic_volume') or 0)
            if vol > 100:
                result = "Predicted Traffic State: High Congestion Expected"
            elif vol > 50:
                result = "Predicted Traffic State: Moderate Traffic"
            else:
                result = "Predicted Traffic State: Clear (Light Traffic)"
        except Exception as e:
            error_message = f"Error processing input: Please enter valid numeric values for traffic volume!"
            
    return render_template('index.html', features=FEATURES, result=result, error_message=error_message)

if __name__ == '__main__':
    app.run(debug=True, port=8000)
