import tkinter as tk
from tkinter import *
import random

# Списки слов
bad_words = ["Ты жаба", "Ты урод", "Ты глупец"]
good_words = ["Ты королева", "Ты умница", "Ты красавица", "Ты цветок"]
all_words = bad_words + good_words

# Счетчики нажатий
click_count = 0
found_good_words_count = 0
found_bad_words_count = 0

# Цветовая схема
COLORS = {
    'background': '#2C3E50',
    'primary': '#3498DB',
    'success': '#2ECC71',
    'danger': '#E74C3C',
    'warning': '#F39C12',
    'light': '#ECF0F1',
    'dark': '#34495E',
    'pink': '#E84393',
    'orange': '#FF9F43',
    'purple': '#9B59B6'
}

# Перемешиваем слова в случайном порядке
random.shuffle(all_words)

# Функция для вывода слов в случайном порядке
def show_random_word():
    global click_count
    
    # Создаем новое окно с красивым оформлением
    new_window = tk.Toplevel(root) 
    new_window.title(f"Слово #{click_count + 1}")
    new_window.geometry("400x250")
    new_window.configure(bg=COLORS['light'])
    new_window.resizable(False, False)
    
    # Добавляем красивый заголовок
    header_frame = tk.Frame(new_window, bg=COLORS['primary'], height=60)
    header_frame.pack(fill=X)
    header_frame.pack_propagate(False)
    
    header_label = tk.Label(header_frame, text="Новое слово", 
                          font=("Arial", 16, "bold"), 
                          bg=COLORS['primary'], 
                          fg=COLORS['light'])
    header_label.pack(expand=True)
    
    # Выбираем слово по порядку из перемешанного списка
    if click_count < len(all_words):
        text = all_words[click_count]
    else:
        text = all_words[click_count % len(all_words)]
    
    # Определяем цвет текста в зависимости от типа слова
    text_color = COLORS['danger'] if text in bad_words else COLORS['success']
    
    label = tk.Label(new_window, text=text, 
                    font=("Arial", 20, "bold"), 
                    bg=COLORS['light'], 
                    fg=text_color,
                    pady=20)
    label.pack(expand=True, fill=BOTH)
    
    # Увеличиваем счетчик нажатий
    click_count += 1
    update_counters_display()

# Функция для отметки найденного хорошего слова
def mark_found_good_word():
    global found_good_words_count
    found_good_words_count += 1
    update_counters_display()
    # Анимация кнопки
    animate_button(found_good_button, COLORS['success'])

# Функция для отметки найденного плохого слова
def mark_found_bad_word():
    global found_bad_words_count
    found_bad_words_count += 1
    update_counters_display()
    # Анимация кнопки
    animate_button(found_bad_button, COLORS['danger'])

# Функция для сброса всех счетчиков
def reset_all_counters():
    global click_count, found_good_words_count, found_bad_words_count
    click_count = 0
    found_good_words_count = 0
    found_bad_words_count = 0
    # Снова перемешиваем слова
    random.shuffle(all_words)
    update_counters_display()
    # Анимация кнопки сброса
    animate_button(reset_all_button, COLORS['warning'])

# Функция для сброса только счетчика показов
def reset_click_counter():
    global click_count
    click_count = 0
    # Снова перемешиваем слова
    random.shuffle(all_words)
    update_counters_display()
    # Анимация кнопки
    animate_button(reset_click_button, COLORS['purple'])

# Функция для анимации кнопки
def animate_button(button, color):
    original_color = button.cget('bg')
    button.config(bg=color)
    root.after(200, lambda: button.config(bg=original_color))

# Функция для обновления отображения счетчиков
def update_counters_display():
    total_clicks_label.config(text=f"📊 Показано слов: {click_count}")
    found_good_words_label.config(text=f"✨ Хороших слов: {found_good_words_count}")
    found_bad_words_label.config(text=f"💀 Плохих слов: {found_bad_words_count}")

# Создаем главное окно
root = tk.Tk()
root.title("Генератор слов")
root.geometry("650x550")
root.configure(bg=COLORS['background'])
root.resizable(False, False)

# Заголовок приложения
header_frame = tk.Frame(root, bg=COLORS['primary'], height=80)
header_frame.pack(fill=X, padx=20, pady=20)
header_frame.pack_propagate(False)

header_label = tk.Label(header_frame, text="🎮 Генератор случайных слов", 
                       font=("Arial", 20, "bold"), 
                       bg=COLORS['primary'], 
                       fg=COLORS['light'])
header_label.pack(expand=True)

# Основной контент
content_frame = tk.Frame(root, bg=COLORS['background'])
content_frame.pack(expand=True, fill=BOTH, padx=30, pady=20)

# Счетчики в красивом оформлении
counters_frame = tk.Frame(content_frame, bg=COLORS['dark'], relief=RAISED, bd=2)
counters_frame.pack(fill=X, pady=15)

# Счетчик общего количества показов
total_clicks_frame = tk.Frame(counters_frame, bg=COLORS['dark'])
total_clicks_frame.pack(fill=X, padx=10, pady=10)

total_icon = tk.Label(total_clicks_frame, text="📊", font=("Arial", 14), 
                     bg=COLORS['dark'], fg=COLORS['light'])
total_icon.pack(side=LEFT, padx=5)

total_clicks_label = tk.Label(total_clicks_frame, 
                             text="Показано слов: 0", 
                             font=("Arial", 12, "bold"), 
                             bg=COLORS['dark'], 
                             fg=COLORS['light'])
total_clicks_label.pack(side=LEFT, padx=5)

# Разделитель
separator1 = tk.Frame(counters_frame, bg=COLORS['primary'], height=2)
separator1.pack(fill=X, padx=10)

# Фрейм для счетчиков хороших и плохих слов
stats_frame = tk.Frame(counters_frame, bg=COLORS['dark'])
stats_frame.pack(fill=X, padx=10, pady=10)

# Счетчик хороших слов
good_counter_frame = tk.Frame(stats_frame, bg=COLORS['dark'])
good_counter_frame.pack(side=LEFT, expand=True)

good_icon = tk.Label(good_counter_frame, text="✨", font=("Arial", 14), 
                    bg=COLORS['dark'], fg=COLORS['light'])
good_icon.pack()

found_good_words_label = tk.Label(good_counter_frame, 
                                 text="Хороших слов: 0", 
                                 font=("Arial", 11, "bold"), 
                                 bg=COLORS['dark'], 
                                 fg=COLORS['light'])
found_good_words_label.pack()

# Разделитель между счетчиками
separator2 = tk.Frame(stats_frame, bg=COLORS['primary'], width=2)
separator2.pack(side=LEFT, fill=Y, padx=15)

# Счетчик плохих слов
bad_counter_frame = tk.Frame(stats_frame, bg=COLORS['dark'])
bad_counter_frame.pack(side=LEFT, expand=True)

bad_icon = tk.Label(bad_counter_frame, text="💀", font=("Arial", 14), 
                   bg=COLORS['dark'], fg=COLORS['light'])
bad_icon.pack()

found_bad_words_label = tk.Label(bad_counter_frame, 
                                text="Плохих слов: 0", 
                                font=("Arial", 11, "bold"), 
                                bg=COLORS['dark'], 
                                fg=COLORS['light'])
found_bad_words_label.pack()

# Основная кнопка для показа слов
main_button = tk.Button(content_frame, 
                       text="🎲 Показать случайное слово", 
                       command=show_random_word,
                       font=("Arial", 16, "bold"),
                       bg=COLORS['primary'],
                       fg=COLORS['light'],
                       padx=30,
                       pady=15,
                       bd=0,
                       cursor="hand2")
main_button.pack(pady=25)
main_button.bind("<Enter>", lambda e: main_button.config(bg='#2980B9'))
main_button.bind("<Leave>", lambda e: main_button.config(bg=COLORS['primary']))

# Фрейм для кнопок действий
actions_frame = tk.Frame(content_frame, bg=COLORS['background'])
actions_frame.pack(pady=15)

# Кнопка для отметки найденного хорошего слова
found_good_button = tk.Button(actions_frame, 
                             text="🌸 Я нашла хорошее слово!", 
                             command=mark_found_good_word,
                             font=("Arial", 12, "bold"),
                             bg=COLORS['pink'],
                             fg=COLORS['light'],
                             padx=20,
                             pady=10,
                             bd=0,
                             cursor="hand2")
found_good_button.pack(side=LEFT, padx=8)

# Кнопка для отметки найденного плохого слова
found_bad_button = tk.Button(actions_frame, 
                            text="🍂 Я нашла плохое слово!", 
                            command=mark_found_bad_word,
                            font=("Arial", 12, "bold"),
                            bg=COLORS['orange'],
                            fg=COLORS['light'],
                            padx=20,
                            pady=10,
                            bd=0,
                            cursor="hand2")
found_bad_button.pack(side=LEFT, padx=8)

# Фрейм для кнопок сброса
reset_frame = tk.Frame(content_frame, bg=COLORS['background'])
reset_frame.pack(pady=15)

# Кнопка для сброса счетчика показов
reset_click_button = tk.Button(reset_frame, 
                              text="🔄 Сбросить счетчик показов", 
                              command=reset_click_counter,
                              font=("Arial", 11, "bold"),
                              bg=COLORS['purple'],
                              fg=COLORS['light'],
                              padx=20,
                              pady=8,
                              bd=0,
                              cursor="hand2")
reset_click_button.pack(side=LEFT, padx=5)

# Кнопка для сброса всех счетчиков
reset_all_button = tk.Button(reset_frame, 
                            text="💣 Сбросить все счетчики", 
                            command=reset_all_counters,
                            font=("Arial", 11, "bold"),
                            bg=COLORS['warning'],
                            fg=COLORS['dark'],
                            padx=20,
                            pady=8,
                            bd=0,
                            cursor="hand2")
reset_all_button.pack(side=LEFT, padx=5)

# Подвал с информацией
footer_frame = tk.Frame(root, bg=COLORS['dark'], height=40)
footer_frame.pack(fill=X, side=BOTTOM)
footer_frame.pack_propagate(False)

footer_label = tk.Label(footer_frame, 
                       text="Всего слов в базе: 7 (3 плохих, 4 хороших) • Нажмите 'Показать слово' для начала", 
                       font=("Arial", 9), 
                       bg=COLORS['dark'], 
                       fg=COLORS['light'])
footer_label.pack(expand=True)

# Запускаем приложение
root.mainloop()