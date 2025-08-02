# Import Flask module
from flask import Flask

# Create Flask application instance
app = Flask(__name__)

# Temperature conversion function: Celsius → Fahrenheit
def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return celsius * 9.0 / 5 + 32

# Home route
@app.route('/')
def home():
    """Show usage instructions"""
    return """
    <h1>🌡️ Temperature Converter</h1>
    <p>Usage: <code>/convert/number</code></p>
    <p>Example: <a href="/convert/37">/convert/37</a> (37°C → 98.6°F)</p>
    """

# Conversion route
@app.route('/convert/<celsius>')
def convert(celsius):
    """Handle temperature conversion request"""
    try:
        # Convert input to float and calculate Fahrenheit
        fahrenheit = celsius_to_fahrenheit(float(celsius))
        return f"<b>{celsius}°C</b> = <span style='color:red'>{fahrenheit:.1f}°F</span>"
    except ValueError:
        # Error message for non-numeric input
        return "<p style='color:red'>⚠️ Please enter a valid number!</p>"

# Run the application
if __name__ == '__main__':
    app.run(debug=True)