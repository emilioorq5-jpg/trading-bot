from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    datos = request.json
    print("Señal recibida:", datos)
    # Aquí validas score, ATR, MTF, noticias, etc.
    # Luego llamas a la API de Bybit para abrir la orden
    return jsonify({"estado": "ok"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
