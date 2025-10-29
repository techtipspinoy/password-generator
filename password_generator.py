import random
import string

def generate_passphrase(word_file, num_words=4, num_digits=2, num_special=1):
    """
    Generates a secure password by combining random words from a file with numbers and special characters.

    Args:
        word_file (str): The path to the text file containing the word list.
        num_words (int): The number of words to use in the passphrase.
        num_digits (int): The number of random digits to add.
        num_special (int): The number of random special characters to add.

    Returns:
        str: A randomly generated passphrase.
    """
    try:
        with open(word_file, 'r') as f:
            words = [word.strip() for word in f if word.strip()]
    except FileNotFoundError:
        return f"Error: The file '{word_file}' was not found."

    if not words:
        return "Error: The word list is empty."

    # Select random words
    selected_words = random.sample(words, min(num_words, len(words)))
    
    # Generate random digits
    digits = [random.choice(string.digits) for _ in range(num_digits)]
    
    # Generate random special characters
    special_chars = [random.choice(string.punctuation) for _ in range(num_special)]
    
    # Combine all parts and shuffle them
    password_parts = selected_words + digits + special_chars
    random.shuffle(password_parts)
    
    # Join the parts into a single string
    return "".join(password_parts)

# --- Main execution block ---
if __name__ == "__main__":
    # Define the file and password parameters
    word_list_file = 'words.txt'
    password_length = 4  # Number of words
    digit_count = 2      # Number of digits
    special_char_count = 1 # Number of special characters

    # Generate and print a single password
    new_password = generate_passphrase(word_list_file, password_length, digit_count, special_char_count)
    print(f"Generated Password: {new_password}")

    # Generate and print multiple passwords
    print("\nGenerating 5 new passwords:")
    for _ in range(5):
        print(generate_passphrase(word_list_file, password_length, digit_count, special_char_count))

