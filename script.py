import json
import os
from flask import Flask,render_template,request

app=Flask(__name__)

#save in json
def append_to_json(new_data, filename='bs.json'):
    """Добавляет данные в JSON файл без перезаписи"""
    # Проверяем существование файла и читаем данные
    if os.path.exists(filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    else:
        data = []

    # Добавляем новые данные
    if isinstance(data, list):
        data.append(new_data)
    elif isinstance(data, dict):
        data[str(len(data))] = new_data
    else:
        data = [data, new_data]

    # Записываем обратно
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

    return True

@app.route('/', methods=['GET', 'POST'])
def auth():
    user={}
    loggin=request.form.get('log')
    pasw=request.form.get('pasw')
    user[loggin]=pasw
    append_to_json(user)

    return render_template('rbauth.html')


if __name__=='__main__':
    app.run(debug=True)#вывод ошибок на сайте
