from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = 'data.json'

def load_data():
    if not os.path.exists(DATA_FILE):
        return {'grades': [], 'tasks': []}
    with open(DATA_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@app.route('/')
def index():
    data = load_data()
    grades = data['grades']
    if len(grades) > 0:
        total = sum(item['grade'] for item in grades)
        average = round(total / len(grades), 2)
    else:
        average = 0.0
    return render_template('index.html', grades=grades, tasks=data['tasks'], average=average)

@app.route('/add_grade', methods=['POST'])
def add_grade():
    subject = request.form.get('subject')
    grade = request.form.get('grade')
    if subject and grade:
        data = load_data()
        data['grades'].append({'subject': subject, 'grade': float(grade)})
        save_data(data)
    return redirect(url_for('index'))

@app.route('/add_task', methods=['POST'])
def add_task():
    task_text = request.form.get('task')
    if task_text:
        data = load_data()
        data['tasks'].append({'text': task_text, 'done': False})
        save_data(data)
    return redirect(url_for('index'))

@app.route('/delete_task/<int:task_id>')
def delete_task(task_id):
    data = load_data()
    if 0 <= task_id < len(data['tasks']):
        data['tasks'].pop(task_id)
        save_data(data)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)