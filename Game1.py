# -*- coding: utf-8 -*-
import time
import random

def print_delay(text, delay=1.2):
    """Выводит текст с задержкой"""
    print(text)
    time.sleep(delay)

def get_user_input(prompt, valid_options=None):
    """Безопасный ввод данных от пользователя"""
    while True:
        try:
            user_input = input(prompt).strip().lower()
            if not user_input:
                print_delay("Пожалуйста, введите команду...", 0.5)
                continue
                
            if valid_options and user_input not in valid_options:
                print_delay(f"Доступные команды: {', '.join(valid_options)}", 0.8)
                continue
                
            return user_input
        except KeyboardInterrupt:
            print_delay("\n\nИгра прервана. До свидания!")
            exit()
        except Exception as e:
            print_delay("Произошла ошибка ввода. Попробуйте еще раз.", 0.5)

def start_game():
    """Начало игры"""
    print_delay("🌒 Добро пожаловать, путник, в Замок Древних...")
    print_delay("Ты избран, чтобы пройти испытания Доты и познать силу древних рун.")
    print_delay("В замке тебя ждут две преграды: руны и загадка Стража.")
    print_delay("Твоя цель — открыть врата замка и доказать, что ты достоин знаний Доты.")
    print_delay("...Ты делаешь первый шаг во мрак древних залов...")
    
    input("\nНажми Enter, чтобы продолжить...")
    level_one()

def level_one():
    """Первый уровень - сбор рун"""
    print_delay("\n=== УРОВЕНЬ 1: Испытание Рун ===")
    print_delay("Ты оказываешься в огромном зале, где воздух пропитан магией.")
    print_delay("Перед тобой массивная дверь, покрытая рунами.")
    print_delay("Чтобы открыть её, нужно собрать все руны силы, разбросанные в зале.")

    runes = {"огня", "воды", "земли", "воздуха", "тьмы"}
    inventory = []
    
    rune_descriptions = {
        "огня": "Руна пылает жаром, её трудно удержать в руках.",
        "воды": "Она прохладна и струится меж пальцев, словно живая.",
        "земли": "Тяжёлая и устойчивая, словно сама почва.",
        "воздуха": "Её почти не видно, лишь ветер играет вокруг.",
        "тьмы": "Тёмная и загадочная, излучает силу древнего мира."
    }

    commands = ["взять", "осмотреть", "оставить", "инвентарь", "помощь"]
    
    print_delay("\nДоступные команды: 'взять', 'осмотреть', 'оставить', 'инвентарь', 'помощь'")

    while runes:
        print(f"\n📜 Оставшиеся руны: {', '.join(runes)}")
        
        cmd = get_user_input("Что ты хочешь сделать? ", commands)
        
        if cmd == "взять":
            if not runes:
                print_delay("Все руны уже собраны!")
                continue
                
            print("Доступные руны:", ", ".join(runes))
            choice = get_user_input("Какую руну ты берёшь? ", runes)
            
            runes.remove(choice)
            inventory.append(choice)
            print_delay(f"✨ Ты подобрал руну {choice.upper()}!")
            print_delay(rune_descriptions[choice])
            
        elif cmd == "осмотреть":
            if runes:
                print_delay("Ты внимательно осматриваешь зал...")
                print_delay("На полу мерцают древние символы, призывая тебя.")
                if len(runes) == 1:
                    last_rune = next(iter(runes))
                    print_delay(f"Осталась всего одна руна - {last_rune}...")
            else:
                print_delay("Все руны собраны! Зал наполняется магической энергией.")
                
        elif cmd == "оставить":
            if inventory:
                print("Твои руны:", ", ".join(inventory))
                choice = get_user_input("Какую руну положить обратно? ", inventory)
                
                inventory.remove(choice)
                runes.add(choice)
                print_delay(f"Ты положил руну {choice} обратно на пол.")
            else:
                print_delay("У тебя нет рун, которые можно оставить.")
                
        elif cmd == "инвентарь":
            if inventory:
                print_delay(f"📦 Твои руны: {', '.join(inventory)}")
                print_delay(f"Всего собрано: {len(inventory)} из 5")
            else:
                print_delay("Твой инвентарь пуст.")
                
        elif cmd == "помощь":
            print_delay("Доступные команды:")
            print_delay("'взять' - подобрать руну")
            print_delay("'осмотреть' - осмотреть зал")
            print_delay("'оставить' - вернуть руну")
            print_delay("'инвентарь' - посмотреть собранные руны")
            print_delay("'помощь' - показать эту подсказку")

    # Переход ко второму уровню
    print_delay("\n✨ Все руны начинают светиться, сплетаясь в единый символ.")
    print_delay("Древняя дверь дрожит и медленно открывается...")
    print_delay("Ты проходишь дальше, чувствуя на себе взгляд неизвестных сил.")
    
    input("\nНажми Enter, чтобы продолжить...")
    level_two(inventory)

def level_two(inventory):
    """Второй уровень - загадка Стража"""
    print_delay("\n=== УРОВЕНЬ 2: Загадка Каменного Стража ===")
    print_delay("Ты входишь в зал, где стоит огромный каменный страж.")
    print_delay("Он оживает, когда ты подходишь ближе.")
    print_delay("Страж произносит гулким голосом:\n")
    print_delay("«Путник, лишь тот, кто мудр, сможет пройти дальше.")
    print_delay("Ответь на мою загадку — и я пропущу тебя.»")

    riddles = {
        "Без рук, без ног, а в дверь стучится. Что это?": {"ветер", "ветерок"},
        "Висит груша, нельзя скушать. Что это?": {"лампа", "лампочка"},
        "Сто одежек и все без застежек. Что это?": {"капуста"},
        "Зимой и летом одним цветом. Что это?": {"ёлка", "елка", "сосна", "ель"},
        "Не лает, не кусает, а в дом не пускает. Что это?": {"замок"}
    }

    riddle_question, riddle_answers = random.choice(list(riddles.items()))
    
    hints = {
        "ветер": "Подумай о том, что невидимо, но ощутимо.",
        "лампа": "То, что даёт свет, но не солнце.",
        "капуста": "Много слоёв, но не одежда.",
        "ёлка": "Стоит зелёная, а не трава.",
        "замок": "Стоит на двери, охраняет вход."
    }

    correct_answer = next(iter(riddle_answers))
    
    print_delay("\nСтраж говорит загадку:")
    print_delay(f"«{riddle_question}»")

    hint_given = False
    attempts = 3

    while attempts > 0:
        print(f"\n🎯 Попыток осталось: {attempts}")
        answer = get_user_input("Твой ответ: ")
        
        if answer in riddle_answers:
            print_delay("\n💨 Страж кивнул и отступил в сторону.")
            print_delay("«Ты достоин, путник. Проходи.»")
            ending(inventory)
            return
        else:
            attempts -= 1
            if attempts > 0:
                if not hint_given and attempts == 1:
                    print_delay(f"💡 Подсказка: {hints[correct_answer]}")
                    hint_given = True
                print_delay("«Неверно. Подумай еще.»")
            else:
                print_delay("\n⚡ Страж зарычал: «Ты недостоин! Возвращайся, когда постигнешь мудрость!»")
                game_over()
                return

def ending(inventory):
    """Успешное завершение игры"""
    print_delay("\n=== ФИНАЛ ===")
    print_delay("Ты проходишь мимо стража и оказываешься в святилище света.")
    print_delay("Перед тобой появляется древний алтарь, на котором вспыхивают собранные руны.")
    print_delay(f"📦 Твой инвентарь: {', '.join(inventory)}")
    print_delay("Руны сливаются в символ Доты, и магическая сила наполняет зал.")
    print_delay("Ты доказал, что достоин звания Хранителя Древних.")
    print_delay("Свет заполняет пространство, и замок растворяется во мгле...")
    print_delay("🎉 Поздравляем! Ты прошёл испытания Доты и стал легендой!")
    
    get_user_input("\nНажми Enter, чтобы выйти из игры...")

def game_over():
    """Неудачное завершение игры"""
    print_delay("\n=== ИГРА ОКОНЧЕНА ===")
    print_delay("Ты не смог разгадать загадку и остался пленником Замка Древних.")
    print_delay("Может быть, судьба даст тебе второй шанс...")
    
    choice = get_user_input("Попробуешь снова? (да/нет): ", ["да", "нет"])
    if choice == "да":
        start_game()
    else:
        print_delay("Пусть тьма хранит твоё имя...")

if __name__ == "__main__":
    start_game()