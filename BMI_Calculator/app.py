from flask import Flask, render_template, request

app = Flask(__name__)

def calculate_bmi(height_cm, weight_kg):
    """
    Calculate BMI and return the value and category.
    BMI = weight (kg) / (height (m))^2
    """
    height_m = height_cm / 100  # Convert cm to meters
    bmi = weight_kg / (height_m ** 2)
    
    # Determine BMI category
    if bmi < 18.5:
        category = "Underweight"
    elif 18.5 <= bmi < 24.9:
        category = "Normal"
    elif 25 <= bmi < 29.9:
        category = "Overweight"
    else:  # bmi >= 30
        category = "Obese"
    
    return round(bmi, 2), category

@app.route('/', methods=['GET', 'POST'])
def index():
    bmi_value = None
    category = None
    error = None
    
    if request.method == 'POST':
        try:
            height = float(request.form.get('height'))
            weight = float(request.form.get('weight'))
            
            if height <= 0 or weight <= 0:
                error = "Please enter positive values for height and weight."
            else:
                bmi_value, category = calculate_bmi(height, weight)
        except (ValueError, TypeError):
            error = "Please enter valid numbers for height and weight."
    
    return render_template('index.html', bmi=bmi_value, category=category, error=error)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
