from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import os

app = Flask(__name__)
CORS(app)

def get_db():
    import time
    for i in range(10):
        try:
            return psycopg2.connect(os.environ.get('DATABASE_URL', ''))
        except Exception:
            time.sleep(3)
    return psycopg2.connect(os.environ.get('DATABASE_URL', ''))

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id SERIAL PRIMARY KEY,
            text TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT NOW()
        )
    ''')
    conn.commit()
    cur.close()
    conn.close()

@app.route('/api/data', methods=['GET'])
def get_data():
    conn = get_db()
    cur = conn.cursor()
    cur.execute('SELECT id, text FROM tasks ORDER BY created_at DESC')
    rows = [{'id': r[0], 'text': r[1]} for r in cur.fetchall()]
    cur.close()
    conn.close()
    return jsonify(rows)

@app.route('/api/data', methods=['POST'])
def add_data():
    text = request.json.get('text', '').strip()
    if not text:
        return jsonify({'error': 'text is required'}), 400
    conn = get_db()
    cur = conn.cursor()
    cur.execute('INSERT INTO tasks (text) VALUES (%s) RETURNING id', (text,))
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({'id': new_id, 'text': text}), 201

@app.route('/api/data/<int:item_id>', methods=['DELETE'])
def delete_data(item_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute('DELETE FROM tasks WHERE id = %s', (item_id,))
    conn.commit()
    cur.close()
    conn.close()
    return '', 204

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'student': 'Каримова Роза', 'group': 'COMSE-23'})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
