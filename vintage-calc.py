#!/usr/bin/env python3
"""Calculate wine drinking windows based on vintage and type"""

import sys
from datetime import datetime

AGING_PROFILES = {
    'cabernet': {'min': 5, 'peak_start': 8, 'peak_end': 15, 'max': 25},
    'merlot': {'min': 3, 'peak_start': 5, 'peak_end': 10, 'max': 15},
    'pinot': {'min': 2, 'peak_start': 4, 'peak_end': 8, 'max': 12},
    'chardonnay': {'min': 2, 'peak_start': 3, 'peak_end': 7, 'max': 10},
    'riesling': {'min': 3, 'peak_start': 5, 'peak_end': 15, 'max': 30},
    'port': {'min': 10, 'peak_start': 15, 'peak_end': 40, 'max': 60},
    'champagne': {'min': 3, 'peak_start': 5, 'peak_end': 10, 'max': 20}
}

def calculate_drinking_window(vintage, wine_type):
    """Calculate when a wine should be consumed"""
    wine_type = wine_type.lower()
    if wine_type not in AGING_PROFILES:
        return None
    
    profile = AGING_PROFILES[wine_type]
    current_year = datetime.now().year
    age = current_year - vintage
    
    drink_from = vintage + profile['min']
    peak_start = vintage + profile['peak_start']
    peak_end = vintage + profile['peak_end']
    drink_by = vintage + profile['max']
    
    if age < profile['min']:
        status = f"Too young. Wait until {drink_from}."
    elif age < profile['peak_start']:
        status = f"Drinkable now, but will improve. Peak: {peak_start}-{peak_end}."
    elif age <= profile['peak_end']:
        status = f"At peak drinking window! Enjoy now."
    elif age < profile['max']:
        status = f"Past peak but still good. Drink soon (by {drink_by})."
    else:
        status = f"Likely past its prime. May still be interesting."
    
    return {
        'vintage': vintage,
        'type': wine_type,
        'age': age,
        'status': status,
        'drink_from': drink_from,
        'peak': f"{peak_start}-{peak_end}",
        'drink_by': drink_by
    }

if __name__ == '__main__':
    if len(sys.argv) < 3 or '--help' in sys.argv:
        print('Wine Vintage Calculator')
        print('Usage: vintage-calc.py <vintage> <type>')
        print('Types: cabernet, merlot, pinot, chardonnay, riesling, port, champagne')
        print('Example: vintage-calc.py 2015 cabernet')
        sys.exit(0)
    
    vintage = int(sys.argv[1])
    wine_type = sys.argv[2]
    
    result = calculate_drinking_window(vintage, wine_type)
    
    if result:
        print(f"{result['vintage']} {result['type'].title()} (age: {result['age']} years)")
        print(f"Status: {result['status']}")
        print(f"Drinking window: {result['drink_from']}-{result['drink_by']}")
        print(f"Peak: {result['peak']}")
    else:
        print(f"Unknown wine type: {wine_type}")
        sys.exit(1)
