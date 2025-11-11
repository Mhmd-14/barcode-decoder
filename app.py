from flask import Flask, request, jsonify
from pyzbar.pyzbar import decode
from PIL import Image
import io

app = Flask(__name__)

@app.route('/decode', methods=['POST'])
def decode_barcode():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    image = Image.open(io.BytesIO(file.read()))
    decoded = decode(image)

    if not decoded:
        return jsonify({'message': 'No barcode found'}), 404

    results = [{'data': d.data.decode('utf-8'), 'type': d.type} for d in decoded]
    return jsonify({'results': results})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
