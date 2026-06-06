"""
Utility functions for city numerology calculations.
"""
from datetime import datetime
from pathlib import Path
import os


def get_birth_number(birth_date):
    """Determine the numerological birth number based on the day of birth.
    
    Args:
        birth_date (str or datetime): Date of birth in format 'YYYY-MM-DD' or datetime object
        
    Returns:
        int: Numerological birth number (1-9) based on the day of month
        
    Example:
        >>> get_birth_number('1990-01-15')
        6
        >>> get_birth_number('1985-03-12')
        3
    """
    if isinstance(birth_date, str):
        try:
            birth_date = datetime.strptime(birth_date, '%Y-%m-%d')
        except ValueError:
            try:
                birth_date = datetime.strptime(birth_date, '%d.%m.%Y')
            except ValueError:
                try:
                    birth_date = datetime.strptime(birth_date, '%d/%m/%Y')
                except ValueError:
                    raise ValueError("Неверный формат даты. Используйте YYYY-MM-DD, DD.MM.YYYY или DD/MM/YYYY")
    
    day = birth_date.day
    
    # Map days to numerological groups
    if day in [1, 10, 19, 28]:
        return 1
    elif day in [2, 11, 20, 29]:
        return 2
    elif day in [3, 12, 21, 30]:
        return 3
    elif day in [4, 13, 22, 31]:
        return 4
    elif day in [5, 14, 23]:
        return 5
    elif day in [6, 15, 24]:
        return 6
    elif day in [7, 16, 25]:
        return 7
    elif day in [8, 17, 26]:
        return 8
    elif day in [9, 18, 27]:
        return 9
    else:
        return None


def is_city_suitable(birth_number, city_sum):
    """Check if a city is suitable for a person based on their birth number and city's numerological sum.
    
    Args:
        birth_number (int): Person's numerological birth number (1-9)
        city_sum (int): Numerological sum of the city name
        
    Returns:
        tuple: (is_suitable: bool, reason: str)
        
    Example:
        >>> is_city_suitable(1, 1)
        (True, "Best match - city sum equals your birth number")
        >>> is_city_suitable(1, 6)
        (False, "Not suitable - you will most likely not be able to realize your potential there")
    """
    # Define rules for each birth number
    # Format: {birth_number: {'best': [numbers], 'suitable': [numbers], 'not_suitable': [numbers]}}
    rules = {
        1: {
            'best': [1],
            'suitable': [4, 8, 9],
            'not_suitable': [6, 7]
        },
        2: {
            'best': [2],
            'suitable': [7, 8, 9],
            'not_suitable': [5]
        },
        3: {
            'best': [3],
            'suitable': [5, 6, 7, 9],
            'not_suitable': [4, 8]
        },
        4: {
            'best': [4],
            'suitable': [1, 6],
            'not_suitable': [3, 5]
        },
        5: {
            'best': [5],
            'suitable': [1, 3, 6, 7, 8, 9],  # Can adapt to almost any except 2 and 4
            'not_suitable': [2, 4]
        },
        6: {
            'best': [6],
            'suitable': [3, 4, 9],
            'not_suitable': [1, 8]
        },
        7: {
            'best': [7],
            'suitable': [2, 3],
            'not_suitable': [1, 9]
        },
        8: {
            'best': [8],
            'suitable': [1, 2, 4],
            'not_suitable': [3, 6]
        },
        9: {
            'best': [9],
            'suitable': [1, 2, 3, 6],
            'not_suitable': [7]
        }
    }
    
    if birth_number not in rules:
        return (False, "Неверное число рождения")
    
    rule = rules[birth_number]
    
    if city_sum in rule['best']:
        return (True, "Идеальное совпадение - сумма города равна вашему числу рождения")
    elif city_sum in rule['suitable']:
        return (True, "Подходит - хорошая альтернатива для вашего числа рождения")
    elif city_sum in rule['not_suitable']:
        return (False, "Не подходит - вы, скорее всего, не сможете реализовать свой потенциал там")
    else:
        return (False, "Нейтрально - сумма города не соответствует вашей нумерологической карте")


def is_city_suitable_for_two_dates(birth_number1, birth_number2, city_sum):
    """Check if a city is suitable for two people based on their birth numbers and city's numerological sum.
    
    A city is considered suitable if it's suitable (best or suitable) for BOTH birth numbers
    and not unsuitable for either.
    
    Args:
        birth_number1 (int): First person's numerological birth number (1-9)
        birth_number2 (int): Second person's numerological birth number (1-9)
        city_sum (int): Numerological sum of the city name
        
    Returns:
        tuple: (is_suitable: bool, reason: str, match_quality: str)
        match_quality can be:
        - "ideal_both": City is best match for both
        - "ideal_one": City is best match for one, suitable for the other
        - "suitable_both": City is suitable for both
        - "not_suitable": City is not suitable for at least one
        
    Example:
        >>> is_city_suitable_for_two_dates(1, 2, 8)
        (True, "Подходит для обоих", "suitable_both")
    """
    # Get suitability for both dates
    is_suitable1, reason1 = is_city_suitable(birth_number1, city_sum)
    is_suitable2, reason2 = is_city_suitable(birth_number2, city_sum)
    
    # Check if city is not suitable for either
    if not is_suitable1 or not is_suitable2:
        if not is_suitable1 and not is_suitable2:
            reason = f"Не подходит для обоих (для {birth_number1}: {reason1}, для {birth_number2}: {reason2})"
        elif not is_suitable1:
            reason = f"Не подходит для первого числа ({birth_number1}): {reason1}"
        else:
            reason = f"Не подходит для второго числа ({birth_number2}): {reason2}"
        return (False, reason, "not_suitable")
    
    # Both are suitable, now check quality
    # Get the rules to check if it's "best" match
    rules = {
        1: {'best': [1], 'suitable': [4, 8, 9]},
        2: {'best': [2], 'suitable': [7, 8, 9]},
        3: {'best': [3], 'suitable': [5, 6, 7, 9]},
        4: {'best': [4], 'suitable': [1, 6]},
        5: {'best': [5], 'suitable': [1, 3, 6, 7, 8, 9]},
        6: {'best': [6], 'suitable': [3, 4, 9]},
        7: {'best': [7], 'suitable': [2, 3]},
        8: {'best': [8], 'suitable': [1, 2, 4]},
        9: {'best': [9], 'suitable': [1, 2, 3, 6]}
    }
    
    is_best1 = city_sum in rules[birth_number1]['best']
    is_best2 = city_sum in rules[birth_number2]['best']
    
    if is_best1 and is_best2:
        return (True, "Идеальное совпадение для обоих - сумма города равна числам рождения обоих", "ideal_both")
    elif is_best1 or is_best2:
        return (True, f"Идеальное совпадение для одного ({birth_number1 if is_best1 else birth_number2}), подходит для другого", "ideal_one")
    else:
        return (True, "Подходит для обоих - хорошая альтернатива для чисел рождения обоих", "suitable_both")


def city_name_to_number_sum(city_name):
    """Convert letters in a city name to numbers according to Russian/English alphabet tables
    and calculate the numerological sum (reduced to a single digit 1-9).
    
    Args:
        city_name (str): Name of a city (can be in Russian or English)
        
    Returns:
        int: Numerological sum (1-9) after reducing the sum of numbers corresponding to letters
        
    Example:
        >>> city_name_to_number_sum("Moscow")
        8
        >>> city_name_to_number_sum("Москва")
        1
    """
    # Russian alphabet mapping (number -> letters)
    russian_mapping = {
        'А': 1, 'И': 1, 'С': 1, 'Ъ': 1,
        'Б': 2, 'Й': 2, 'Т': 2, 'Ы': 2,
        'В': 3, 'К': 3, 'У': 3, 'Ь': 3,
        'Г': 4, 'Л': 4, 'Ф': 4, 'Э': 4,
        'Д': 5, 'М': 5, 'Х': 5, 'Ю': 5,
        'Е': 6, 'Н': 6, 'Ц': 6, 'Я': 6,
        'Ё': 7, 'О': 7, 'Ч': 7,
        'Ж': 8, 'П': 8, 'Ш': 8,
        'З': 9, 'Р': 9, 'Щ': 9
    }
    
    # English alphabet mapping (number -> letters)
    english_mapping = {
        'A': 1, 'J': 1, 'S': 1,
        'B': 2, 'K': 2, 'T': 2,
        'C': 3, 'L': 3, 'U': 3,
        'D': 4, 'M': 4, 'V': 4,
        'E': 5, 'N': 5, 'W': 5,
        'F': 6, 'O': 6, 'X': 6,
        'G': 7, 'P': 7, 'Y': 7,
        'H': 8, 'Q': 8, 'Z': 8,
        'I': 9, 'R': 9
    }
    
    # Convert to uppercase for case-insensitive matching
    city_name_upper = city_name.upper()
    total_sum = 0
    
    for letter in city_name_upper:
        # Check if it's a Russian letter
        if letter in russian_mapping:
            total_sum += russian_mapping[letter]
        # Check if it's an English letter
        elif letter in english_mapping:
            total_sum += english_mapping[letter]
        # Skip spaces, punctuation, and other characters
    
    # Reduce to a single digit (1-9) using numerological reduction
    while total_sum > 9:
        total_sum = sum(int(d) for d in str(total_sum))
    
    return total_sum


def get_city_names_from_file(file):
    """Read city names from an uploaded file.
    
    Args:
        file: Django uploaded file object
        
    Returns:
        list: List of city names (stripped of whitespace)
    """
    try:
        city_names = []
        for line in file:
            decoded_line = line.decode('utf-8').strip()
            if decoded_line:
                city_names.append(decoded_line)
        return city_names
    except Exception as e:
        raise ValueError(f"Ошибка при чтении файла: {e}")


def get_default_city_names():
    """Read city names from the default russia.txt file.
    
    Returns:
        list: List of city names from russia.txt (stripped of whitespace)
    """
    # Get the project root directory (where russia.txt is located)
    base_dir = Path(__file__).resolve().parent.parent
    russia_file_path = base_dir / 'russia.txt'
    
    try:
        city_names = []
        with open(russia_file_path, 'r', encoding='utf-8') as f:
            for line in f:
                stripped_line = line.strip()
                if stripped_line:
                    city_names.append(stripped_line)
        return city_names
    except FileNotFoundError:
        raise ValueError(f"Файл russia.txt не найден по пути: {russia_file_path}")
    except Exception as e:
        raise ValueError(f"Ошибка при чтении файла russia.txt: {e}")
