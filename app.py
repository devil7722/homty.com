
from flask import Flask, jsonify, send_from_directory, request
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
import os
load_dotenv()
app = Flask(__name__, static_folder='../frontend/public', static_url_path='/')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///homty.db')
db = SQLAlchemy(app)
@app.route('/health')
def health():
    return jsonify({'status':'ok'})
@app.route('/', defaults={'path':''})
@app.route('/<path:path>')
def spa(path):
    if path and os.path.exists(os.path.join(app.static_folder or '', path)):
        return send_from_directory(app.static_folder, path)
    return send_from_directory(app.static_folder, 'index.html')
if __name__=='__main__':
    app.run(host='0.0.0.0', port=int(os.getenv('PORT',5000)))

