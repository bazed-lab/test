from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    message = None
    message_type = None
    user_text = ''

    if request.method == 'POST':
        user_text = request.form.get('text', '').strip()

        if not user_text:
            message = 'Пожалуйста, введите текст'
            message_type = 'error'
        else:
            # Обрабатываем полученный текст
            print(f"Получен текст от пользователя: {user_text}")
            message = f'Текст успешно отправлен на сервер: "{user_text}"'
            message_type = 'success'

    return render_template('index.html',
                           message=message,
                           message_type=message_type,
                           user_text=user_text)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)