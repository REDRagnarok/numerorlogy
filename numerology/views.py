"""
Views for the numerology application.
"""
from django.shortcuts import render
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.urls import reverse
import json

from .forms import NumerologyForm
from .utils import (
    get_birth_number,
    is_city_suitable,
    is_city_suitable_for_two_dates,
    city_name_to_number_sum,
    get_city_names_from_file,
    get_default_city_names
)


def index(request):
    """Main view for the numerology calculator."""
    if request.method == 'POST':
        form = NumerologyForm(request.POST, request.FILES)
        if form.is_valid():
            # Get birth dates
            birth_date1_str = form.cleaned_data['birth_date1']
            mode = form.cleaned_data['mode']
            
            try:
                birth_number1 = get_birth_number(birth_date1_str)
                if birth_number1 is None:
                    messages.error(request, "Неверный формат даты рождения 1")
                    return render(request, 'numerology/index.html', {'form': form})
                
                birth_numbers = [birth_number1]
                birth_dates = [birth_date1_str]
                
                if mode == 'double':
                    birth_date2_str = form.cleaned_data['birth_date2']
                    birth_number2 = get_birth_number(birth_date2_str)
                    if birth_number2 is None:
                        messages.error(request, "Неверный формат даты рождения 2")
                        return render(request, 'numerology/index.html', {'form': form})
                    birth_numbers.append(birth_number2)
                    birth_dates.append(birth_date2_str)
                
                # Get cities
                input_mode = form.cleaned_data['input_mode']
                cities = []
                
                if input_mode == 'city':
                    city_name = form.cleaned_data['city_name'].strip()
                    if city_name:
                        cities = [city_name]
                else:  # file mode
                    city_file = form.cleaned_data['city_file']
                    if city_file:
                        try:
                            cities = get_city_names_from_file(city_file)
                            if not cities:
                                messages.error(request, "Файл не содержит названий городов")
                                return render(request, 'numerology/index.html', {'form': form})
                        except ValueError as e:
                            messages.error(request, str(e))
                            return render(request, 'numerology/index.html', {'form': form})
                    else:
                        # Use default russia.txt file when no file is uploaded
                        try:
                            cities = get_default_city_names()
                            if not cities:
                                messages.error(request, "Файл russia.txt пуст или не найден")
                                return render(request, 'numerology/index.html', {'form': form})
                        except ValueError as e:
                            messages.error(request, str(e))
                            return render(request, 'numerology/index.html', {'form': form})
                
                # Calculate results
                raw_results = []
                for city_name in cities:
                    city_sum = city_name_to_number_sum(city_name)
                    
                    if len(birth_numbers) == 1:
                        is_suitable, reason = is_city_suitable(birth_numbers[0], city_sum)
                        status = "✓ ПОДХОДИТ" if is_suitable else "✗ НЕ ПОДХОДИТ"
                        quality = ""
                    else:
                        is_suitable, reason, match_quality = is_city_suitable_for_two_dates(
                            birth_numbers[0], birth_numbers[1], city_sum)
                        status = "✓ ПОДХОДИТ" if is_suitable else "✗ НЕ ПОДХОДИТ"
                        quality_map = {
                            "ideal_both": "Идеально для обоих",
                            "ideal_one": "Идеально для одного",
                            "suitable_both": "Подходит для обоих",
                            "not_suitable": "Не подходит"
                        }
                        quality = quality_map.get(match_quality, match_quality)
                        if quality:
                            reason = f"{reason} ({quality})"
                    
                    raw_results.append({
                        'city': city_name,
                        'sum': city_sum,
                        'status': status,
                        'reason': reason,
                        'suitable': is_suitable
                    })

                results = sorted(raw_results, key= lambda f:f['suitable'])

                suitable_count = sum(1 for r in results if r['suitable'])
                
                # Serialize results for JavaScript
                results_json = json.dumps(results, ensure_ascii=False)
                birth_numbers_json = json.dumps(birth_numbers, ensure_ascii=False)
                birth_dates_json = json.dumps(birth_dates, ensure_ascii=False)
                
                context = {
                    'form': form,
                    'results': results,
                    'results_json': results_json,
                    'birth_numbers': birth_numbers,
                    'birth_numbers_json': birth_numbers_json,
                    'birth_dates': birth_dates,
                    'birth_dates_json': birth_dates_json,
                    'suitable_count': suitable_count,
                    'total_count': len(cities),
                }
                
                return render(request, 'numerology/index.html', context)
                
            except ValueError as e:
                messages.error(request, str(e))
        else:
            messages.error(request, "Пожалуйста, исправьте ошибки в форме")
    else:
        form = NumerologyForm()
    
    context = {
        'form': form,
        'results': [],
        'results_json': '[]',
        'birth_numbers': [],
        'birth_numbers_json': '[]',
        'birth_dates': [],
        'birth_dates_json': '[]',
        'suitable_count': 0,
        'total_count': 0,
    }
    return render(request, 'numerology/index.html', context)

def reset(request):
    return HttpResponseRedirect(reverse('index'))


def download_results(request):
    """Download results as a text file."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            results = data.get('results', [])
            birth_numbers = data.get('birth_numbers', [])
            birth_dates = data.get('birth_dates', [])
            
            response = HttpResponse(content_type='text/plain; charset=utf-8')
            response['Content-Disposition'] = 'attachment; filename="suitable_cities.txt"'
            
            if len(birth_numbers) == 1:
                response.write(f"Подходящие города для числа рождения: {birth_numbers[0]}\n")
                response.write(f"Дата рождения: {birth_dates[0]}\n")
            else:
                response.write(f"Подходящие города для чисел рождения: {birth_numbers[0]} и {birth_numbers[1]}\n")
                response.write(f"Дата 1: {birth_dates[0]}, Дата 2: {birth_dates[1]}\n")
            response.write("=" * 60 + "\n\n")
            
            for result in results:
                if result.get('suitable'):
                    response.write(f"{result['city']} (сумма: {result['sum']}, {result['reason']})\n")
            
            return response
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request'}, status=400)
