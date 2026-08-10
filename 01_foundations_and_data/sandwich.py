def make_sandwich(bread_type, filling, cheese="none", toasted=False):
    start_text = "Making a toasted " if toasted else "Making a "
    
    if cheese != "none" and cheese is not None:
        cheese_text = f" and {cheese} cheese."
    else:
        cheese_text = "."
        
    return f"{start_text}{bread_type} sandwich with {filling}{cheese_text}"


# --- Test Cases ---
print(make_sandwich("wheat", "turkey", "cheddar", True))
print(make_sandwich("rye", "ham"))