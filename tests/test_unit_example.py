
def validate_item_length(item, max_length=50):
   
    if not item or item.strip() == "":
        return False
    if len(item) > max_length:
        return False
    
    return True


def test_valid_short_item():
    assert validate_item_length("Machine Learning in Production") is True

def test_empty_item():
    assert validate_item_length("") is False

def test_whitespace_item():
    assert validate_item_length("   ") is False

def test_item_exceeds_max_length():
    long_string = "a" * 51 
    assert validate_item_length(long_string) is False

def test_item_at_max_length():
    max_string = "b" * 50
    assert validate_item_length(max_string) is True