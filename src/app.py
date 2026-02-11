from flask import Flask, render_template, request

app = Flask(__name__)



RESORT_DATA = {
    "Steamboat": {"snow": 12, "temp": 24, "wind": 3},
    "Aspen": {"snow": 10, "temp": 22, "wind": 4},
    "Breckenridge": {"snow": 15, "temp": 26, "wind": 5},
    "Keystone": {"snow": 18, "temp": 28, "wind": 6},
    "Vail": {"snow": 20, "temp": 30, "wind": 7},
    "Beaver Creek": {"snow": 13, "temp": 32, "wind": 8},
    "Crested Butte": {"snow": 8, "temp": 34, "wind": 9},
    "Telluride": {"snow": 0, "temp": 36, "wind": 10},
    "Winter Park": {"snow": 15, "temp": 38, "wind": 11},
}

def calculate_skiscore(snow, temp, wind):
    score = (snow * 5) - wind * .05 + abs(temp - 25) * .02
    return max(0, min(score, 100))

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    resort_name = None
    
    if request.method == 'POST':
        # Get user input from the form
        resort_name = request.form.get('resort_name')
        
        # Logic to "Analyze" data
        if resort_name in RESORT_DATA:
            data = RESORT_DATA[resort_name]
            score = calculate_skiscore(data['snow'], data['temp'], data['wind'])
            result = f"The SkiScore for {resort_name} is {score}/100 based on {data['snow']}\" of new snow."
        else:
            result = f"Sorry, we don't have data for '{resort_name}' yet."

    # This satisfies the requirement to return a form and display text
    return f'''
        <h1>Colorado SkiScore Search</h1>
        <form method="POST">
            <p>Enter Resort Name (Steamboat, Vail, Winter Park, Breckenridge, Keystone, Beaver Creek, Crested Butte, Telluride):</p>
            <input type="text" name="resort_name" placeholder="Resort Name">
            <input type="submit" value="Check Score!">
        </form>
        <div id="result">
            <h3>{result if result else ""}</h3>
        </div>
    '''
if __name__ == '__main__':
    app.run(debug=True)