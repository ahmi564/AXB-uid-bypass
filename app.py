from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('uid pypass.html')

@app.route('/activate', methods=['POST'])
def activate():
    data = request.json
    uid = data.get('uid', '').strip()

    if not uid:
        return jsonify({'error': 'UID is required'}), 400

    # یہاں آپ اپنی پسند کے مطابق ڈیٹا بیس میں محفوظ کر سکتے ہیں یا لاگنگ کر سکتے ہیں
    return jsonify({
        'message': f'UID {uid} activated successfully',
        'valid_for_days': 3
    })

if __name__ == '__main__':
    app.run(debug=True)