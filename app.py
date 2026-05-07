from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# URL destino para los webhooks
TARGET_URL = "http://142.93.11.7:5000/api/v1/water-level"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/set-level', methods=['POST'])
def set_level():
    data = request.get_json()
    if not data or 'state' not in data:
        return jsonify({"error": "Missing 'state' in payload"}), 400
        
    state = data.get('state')
    
    if state not in ['high', 'low']:
        return jsonify({"error": "Invalid state"}), 400
        
    try:
        # Hacemos la petición POST al servidor remoto
        response = requests.post(
            TARGET_URL,
            json={"state": state},
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        # Devolvemos la respuesta del servidor original al cliente
        return jsonify({
            "status_code": response.status_code, 
            "response": response.text
        }), response.status_code
        
    except requests.exceptions.RequestException as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Usamos el puerto 8000 localmente para no interferir si el puerto 5000 ya está en uso
    app.run(debug=True, port=8000)
