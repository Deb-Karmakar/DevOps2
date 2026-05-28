from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the flask app"

@app.route('/hello/<name>')
def hello(name):
    count = 0
    # Read the previous count from the file
    if os.path.exists('count.txt'):
        with open('count.txt', 'r') as f:
            try:
                count = int(f.read().strip())
            except ValueError:
                count = 0
                
    # Increment the count
    count += 1
    
    # Save the new count back to the file
    with open('count.txt', 'w') as f:
        f.write(str(count))
        
    return f"hello {name} <br> this site has been visited {count} times"

if __name__ == '__main__':
    # Run on port 5000 as specified in the video
    app.run(host='0.0.0.0', port=5000)