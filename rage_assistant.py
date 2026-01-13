#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rage Voice Assistant - голосовий помічник для Windows
Розпізнає українську команду "калькулятор" і відкриває системний калькулятор Windows.
"""

import speech_recognition as sr
import subprocess
import pyttsx3
import sys
import time


class RageAssistant:
    """Голосовий помічник Rage для Windows"""
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.setup_voice()
        
    def setup_voice(self):
        """Налаштування голосу для відповідей"""
        try:
            voices = self.engine.getProperty('voices')
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 0.9)
        except Exception as e:
            print(f"⚠️  Помилка налаштування голосу: {e}")
    
    def speak(self, text):
        """Промовити текст"""
        try:
            print(f"🔊 Rage: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"⚠️  Помилка синтезу мовлення: {e}")
    
    def open_calculator(self):
        """Відкрити системний калькулятор Windows"""
        try:
            subprocess.Popen('calc.exe')
            print("✅ Калькулятор успішно відкрито!")
            self.speak("Відкриваю калькулятор")
            return True
        except Exception as e:
            print(f"❌ Помилка при відкритті калькулятора: {e}")
            self.speak("Помилка при відкритті калькулятора")
            return False
    
    def listen(self):
        """Слухати команду з мікрофону"""
        with sr.Microphone() as source:
            print("\n🎤 Слухаю...")
            
            try:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                return audio
            except sr.WaitTimeoutError:
                print("⏱️  Тиша... продовжую слухати")
                return None
            except Exception as e:
                print(f"⚠️  Помилка при прослуховуванні: {e}")
                return None
    
    def recognize_command(self, audio):
        """Розпізнати команду з аудіо"""
        if audio is None:
            return None
        
        try:
            command = self.recognizer.recognize_google(audio, language='uk-UA')
            print(f"📝 Розпізнано: '{command}'")
            return command.lower()
        except sr.UnknownValueError:
            print("🤷 Не вдалося розпізнати мовлення")
            return None
        except sr.RequestError as e:
            print(f"❌ Помилка сервісу розпізнавання: {e}")
            return None
        except Exception as e:
            print(f"⚠️  Несподівана помилка: {e}")
            return None
    
    def process_command(self, command):
        """Обробити розпізнану команду"""
        if command is None:
            return
        
        if 'калькулятор' in command or 'калькулятора' in command or 'calculator' in command:
            print("🎯 Команда розпізнана: відкрити калькулятор")
            self.open_calculator()
        else:
            print(f"❓ Невідома команда: '{command}'")
            print("💡 Спробуйте сказати: 'калькулятор'")
    
    def run(self):
        """Головний цикл роботи помічника"""
        print("=" * 60)
        print("🤖 Rage Voice Assistant запущено!")
        print("=" * 60)
        print("📢 Я готовий слухати ваші команди!")
        print("💬 Скажіть 'калькулятор' щоб відкрити калькулятор Windows")
        print("⌨️  Натисніть Ctrl+C для виходу")
        print("=" * 60)
        
        self.speak("Привіт! Я Rage, ваш голосовий помічник. Готовий слухати команди.")
        
        try:
            while True:
                audio = self.listen()
                
                if audio is not None:
                    command = self.recognize_command(audio)
                    self.process_command(command)
                
                time.sleep(0.5)
                
        except KeyboardInterrupt:
            print("\n\n👋 Rage вимикається... До побачення!")
            self.speak("До побачення!")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌ Критична помилка: {e}")
            sys.exit(1)


def check_microphone():
    """Перевірити доступність мікрофону"""
    try:
        mic_list = sr.Microphone.list_microphone_names()
        if not mic_list:
            print("❌ Мікрофон не знайдено!")
            print("💡 Підключіть мікрофон і спробуйте знову.")
            return False
        
        print(f"✅ Знайдено мікрофонів: {len(mic_list)}")
        print(f"📱 Використовується: {mic_list[0]}")
        return True
    except Exception as e:
        print(f"❌ Помилка перевірки мікрофону: {e}")
        return False


def main():
    """Головна функція запуску"""
    print("\n🚀 Ініціалізація Rage Voice Assistant...\n")
    
    if not check_microphone():
        sys.exit(1)
    
    try:
        assistant = RageAssistant()
        assistant.run()
    except Exception as e:
        print(f"\n❌ Помилка запуску: {e}")
        print("\n💡 Переконайтеся, що:")
        print("   - Мікрофон підключено")
        print("   - Встановлено всі залежності (pip install -r requirements.txt)")
        print("   - У вас є доступ до Інтернету (для розпізнавання мовлення)")
        sys.exit(1)


if __name__ == "__main__":
    main()
