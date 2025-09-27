from flask import Flask, render_template
import random

app = Flask(__name__)

rolls = []

@app.route('/')
def home():
    return render_template('index.html',
                           total_rolls=len(rolls),
                           last_roll=rolls[-1] if rolls else None)

@app.route('/roll')
def roll():
    number = random.randint(1, 6)
    rolls.append(number)

    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>You Rolled</title>
        <style>
            body {{
                font-family: Arial, Helvetica, sans-serif;
                text-align: center;
                background: linear-gradient(-45deg, #ff6b6b, #ffcc70, #4a90e2, #50e3c2);
                background-size: 400% 400%;
                animation: gradientBG 15s ease infinite;
                color: white;
                padding: 50px;
            }}
            @keyframes gradientBG {{
                0% {{ background-position: 0% 50%; }}
                50% {{ background-position: 100% 50%; }}
                100% {{ background-position: 0% 50%; }}
            }}
            h1 {{
                font-size: 3em;
                margin-bottom: 20px;
                animation: fadeIn 1s ease;
            }}
            @keyframes fadeIn {{
                0% {{ opacity: 0; }}
                100% {{ opacity: 1; }}
            }}
            .dice {{
                font-size: 6em;
                margin: 30px;
                display: inline-block;
                animation: shake 1s ease;
            }}
            @keyframes shake {{
                0% {{ transform: rotate(0); }}
                25% {{ transform: rotate(20deg); }}
                50% {{ transform: rotate(-20deg); }}
                75% {{ transform: rotate(10deg); }}
                100% {{ transform: rotate(0); }}
            }}
            .home-btn {{
                display: inline-block;
                margin-top: 30px;
                padding: 15px 30px;
                font-size: 1.2em;
                background-color: #ff6b6b;
                color: white;
                text-decoration: none;
                border-radius: 10px;
                transition: all 0.3s ease;
                box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            }}
            .home-btn:hover {{
                background-color: #ff5252;
                transform: scale(1.1);
            }}
        </style>
    </head>
    <body>
        <h1>You Rolled: {number}</h1>
        <div class="dice">🎲</div>
        <br>
        <a href="/" class="home-btn">🏠 Home</a>
    </body>
    </html>
    '''

@app.route('/history')
def history():
    if not rolls:
        return '''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Roll History</title>
            <style>
                body {
                    font-family: Arial, Helvetica, sans-serif;
                    text-align: center;
                    background: linear-gradient(-45deg, #43cea2, #185a9d, #ff6b6b, #f7971e);
                    background-size: 400% 400%;
                    animation: gradientBG 15s ease infinite;
                    color: white;
                    padding: 50px;
                }
                @keyframes gradientBG {
                    0% { background-position: 0% 50%; }
                    50% { background-position: 100% 50%; }
                    100% { background-position: 0% 50%; }
                }
                h1 {
                    font-size: 3em;
                    margin-bottom: 20px;
                    animation: fadeIn 1.5s ease;
                }
                @keyframes fadeIn {
                    0% { opacity: 0; transform: translateY(-20px); }
                    100% { opacity: 1; transform: translateY(0); }
                }
                .msg {
                    font-size: 1.5em;
                    margin-top: 20px;
                    animation: fadeIn 2s ease;
                }
                .home-btn {
                    display: inline-block;
                    margin-top: 30px;
                    padding: 15px 30px;
                    font-size: 1.2em;
                    background-color: #ff6b6b;
                    color: white;
                    text-decoration: none;
                    border-radius: 10px;
                    transition: all 0.3s ease;
                    box-shadow: 0 5px 15px rgba(0,0,0,0.3);
                }
                .home-btn:hover {
                    background-color: #ff5252;
                    transform: scale(1.1);
                }
            </style>
        </head>
        <body>
            <h1>No rolls yet 🎲</h1>
            <a href="/" class="home-btn">🏠 Go Home</a>
        </body>
        </html>
        '''

    # if there are rolls
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Roll History</title>
        <style>
            body {
                font-family: Arial, Helvetica, sans-serif;
                text-align: center;
                background: linear-gradient(-45deg, #43cea2, #185a9d, #ff6b6b, #f7971e);
                background-size: 400% 400%;
                animation: gradientBG 15s ease infinite;
                color: white;
                padding: 50px;
            }
            @keyframes gradientBG {
                0% { background-position: 0% 50%; }
                50% { background-position: 100% 50%; }
                100% { background-position: 0% 50%; }
            }
            h1 {
                font-size: 3em;
                margin-bottom: 20px;
                animation: fadeIn 1s ease;
            }
            @keyframes fadeIn {
                0% { opacity: 0; transform: translateY(-20px); }
                100% { opacity: 1; transform: translateY(0); }
            }
            .roll-item {
                font-size: 1.5em;
                margin: 10px 0;
                animation: slideIn 0.5s ease;
            }
            @keyframes slideIn {
                0% { opacity: 0; transform: translateX(-50px); }
                100% { opacity: 1; transform: translateX(0); }
            }
            .home-btn {
                display: inline-block;
                margin-top: 30px;
                padding: 15px 30px;
                font-size: 1.2em;
                background-color: #ff6b6b;
                color: white;
                text-decoration: none;
                border-radius: 10px;
                transition: all 0.3s ease;
                box-shadow: 0 5px 15px rgba(0,0,0,0.3);
            }
            .home-btn:hover {
                background-color: #ff5252;
                transform: scale(1.1);
            }
        </style>
    </head>
    <body>
        <h1>🎲 All Your Rolls</h1>
    '''
    for i, roll in enumerate(rolls, 1):
        html += f'<p class="roll-item">Roll {i}: {roll}</p>'
    html += '''
        <a href="/" class="home-btn">🏠 Go Home</a>
    </body>
    </html>
    '''
    return html
if __name__=="__main__":
    app.run(debug  =True)
