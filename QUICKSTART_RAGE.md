# 🚀 Швидкий старт - Rage Voice Assistant

## Встановлення за 3 кроки

### 1️⃣ Встановіть Python
Завантажте Python 3.8+ з [python.org](https://www.python.org/downloads/)

### 2️⃣ Встановіть залежності

```bash
# Створіть віртуальне середовище (рекомендовано)
python -m venv venv
venv\Scripts\activate

# Встановіть pipwin для PyAudio
pip install pipwin
pipwin install pyaudio

# Встановіть інші залежності
pip install -r requirements.txt
```

### 3️⃣ Запустіть Rage

```bash
python rage_assistant.py
```

## 🎯 Перша команда

1. Дочекайтеся повідомлення: **"🎤 Слухаю..."**
2. Скажіть: **"калькулятор"**
3. Калькулятор Windows відкриється автоматично! ✨

## ⚡ Швидке усунення проблем

### Проблема: PyAudio не встановлюється
```bash
pip install pipwin
pipwin install pyaudio
```

### Проблема: Мікрофон не знайдено
- Перевірте підключення мікрофону
- Дайте дозвіл на використання мікрофону в Windows

### Проблема: Не розпізнається мовлення
- Говоріть чіткіше
- Перевірте Інтернет-з'єднання
- Зменшіть фоновий шум

## 📖 Детальна документація

Дивіться [RAGE_README.md](RAGE_README.md) для повної документації.

---

**Готово! Насолоджуйтесь Rage! 🎉**
