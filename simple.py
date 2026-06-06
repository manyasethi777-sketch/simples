def add_numbers(a: float, b: float) -> float:
    """Returns the sum of two numbers."""
    return a + b

def is_palindrome(text: str) -> bool:
    """
    Checks if a given string reads the same forwards and backwards.
    Ignores spaces and capitalization.
    """
    if not text:
        return False
    cleaned_text = "".join(char.lower() for char in text if char.isalnum())
    return cleaned_text == cleaned_text[::-1]

def calculate_discount(price: float, discount_percent: float) -> float:
    """
    Calculates the final price after applying a percentage discount.
    Raises a ValueError if the inputs are physically impossible.
    """
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid price or discount percentage")
    
    return price - (price * (discount_percent / 100))

def get_first_element(items: list):
    """
    Returns the first element of a list. 
    Returns None if the list is empty.
    """
    if not items:
        return None
    return items[0]

def celsius_to_fahrenheit(celsius: float) -> float:
    """Converts a temperature from Celsius to Fahrenheit."""
    return (celsius * 9/5) + 32