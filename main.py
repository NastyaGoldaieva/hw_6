from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <html>
        <head><title>FaaS Page</title></head>
        <body>
            <h1>Привіт! Це моя сторінка на Railway</h1>
            <p>Ця сторінка працює як безсерверна функція.</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)