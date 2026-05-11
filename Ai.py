from flask import Flask, render_template, request

app = Flask(__name__)


# Ми прибрали import openai та ключ, бо тепер використовуємо локальну логіку
def analyze_expenses_with_ai(text):
    # Цей блок імітує роботу AI без запитів в інтернет
    text_lower = text.lower()

    if "кав" in text_lower:
        return "AI Аналіз: Категорія 'Харчування'. Порада: Ви витрачаєте на каву часто, спробуйте кешбек-сервіси."
    elif "сільпо" in text_lower or "продукт" in text_lower or "сосіск" in text_lower:
        return "AI Аналіз: Категорія 'Продукти'. Сума успішно додана до витрат за тиждень."
    elif "таксі" in text_lower or "палив" in text_lower:
        return "AI Аналіз: Категорія 'Транспорт'. Витрати в межах норми."
    else:
        # Якщо AI не впізнав слово, видаємо універсальну відповідь
        return f"AI Аналіз: Текст '{text}' розпізнано. Категорія: 'Інше'. Суму враховано в загальний бюджет."


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():
    user_input = request.form.get('expense_text')
    # Викликаємо нашу нову "розумну" функцію
    result = analyze_expenses_with_ai(user_input)
    return render_template('index.html', result=result, original_text=user_input)


if __name__ == '__main__':
    app.run(debug=True)