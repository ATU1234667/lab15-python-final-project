import json
from pathlib import Path

DATA = Path(__file__).with_name('sample_data.json')


def validate(scores):
    if not isinstance(scores, list):
        raise ValueError('Нужен список оценок')
    for score in scores:
        if type(score) is not int or not 0 <= score <= 100:
            raise ValueError('Оценки должны быть целыми числами от 0 до 100')


def load_scores(path=DATA):
    scores = json.loads(path.read_text(encoding='utf-8'))
    validate(scores)
    return scores


def save_scores(scores, path=DATA):
    validate(scores)
    path.write_text(json.dumps(scores), encoding='utf-8')


def analyze(scores):
    validate(scores)
    categories = {'0-49': 0, '50-69': 0, '70-89': 0, '90-100': 0}
    passed = 0
    for score in scores:
        if score >= 50:
            passed += 1
        if score < 50:
            categories['0-49'] += 1
        elif score < 70:
            categories['50-69'] += 1
        elif score < 90:
            categories['70-89'] += 1
        else:
            categories['90-100'] += 1
    return {'average': sum(scores) / len(scores) if scores else None,
            'min': min(scores) if scores else None,
            'max': max(scores) if scores else None,
            'passed': passed, 'categories': categories}


def show(scores):
    result = analyze(scores)
    print('Оценки:', scores)
    if scores:
        print('Средний балл:', round(result['average'], 2))
        print('Минимум:', result['min'])
        print('Максимум:', result['max'])
    else:
        print('Нет оценок: среднее, минимум и максимум не определены')
    print('Успешных (>=50):', result['passed'])
    for name, count in result['categories'].items():
        print(name + ':', count)


def main():
    while True:
        print('\n1 - Анализ файла\n2 - Ввести и сохранить оценки\n0 - Выход')
        choice = input('Выбор: ').strip()
        try:
            if choice == '1':
                show(load_scores())
            elif choice == '2':
                scores = [int(x) for x in input('Оценки через пробел: ').split()]
                save_scores(scores)
                print('Данные сохранены')
                show(scores)
            elif choice == '0':
                break
            else:
                print('Неизвестный пункт меню')
        except (ValueError, OSError) as error:
            print('Ошибка:', error)


if __name__ == '__main__':
    main()
