
import secrets
import string
import math

MIN_PASSWORD_LENGTH = 8
MAX_PASSWORD_LENGTH = 64

CHARACTER_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "numbers": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{};:,.?/<>"
}


def validate_password_options(length, options):
    """
    Validate password length and selected character categories.

    Raises:
        ValueError: If the supplied configuration is invalid.
    """

    if isinstance(length, bool) or not isinstance(length, int):
        raise ValueError("Password length must be an integer.")

    if not MIN_PASSWORD_LENGTH <= length <= MAX_PASSWORD_LENGTH:
        raise ValueError(
            f"Password length must be between "
            f"{MIN_PASSWORD_LENGTH} and {MAX_PASSWORD_LENGTH}."
        )

    if not isinstance(options, dict):
        raise ValueError("Character options must be provided as a dictionary.")

    if set(options.keys()) != set(CHARACTER_SETS.keys()):
        raise ValueError("Invalid character category configuration.")

    if any(not isinstance(value, bool) for value in options.values()):
        raise ValueError("Character selections must be boolean values.")

    if not any(options.values()):
        raise ValueError("Select at least one character category.")


def generate_password(length, options):
    """
    Generate a secure password using the selected character categories.

    Every selected category is guaranteed to appear at least once.
    """

    validate_password_options(length, options)

    selected_sets = [
        CHARACTER_SETS[category]
        for category, selected in options.items()
        if selected
    ]

    # Ensure at least one character from each selected category.
    password_characters = [
        secrets.choice(character_set)
        for character_set in selected_sets
    ]

    # Combine selected character sets into one pool.
    character_pool = "".join(selected_sets)

    # Fill the remaining password length.
    remaining_length = length - len(password_characters)

    password_characters.extend(
        secrets.choice(character_pool)
        for _ in range(remaining_length)
    )

    # Randomize the character positions.
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


def estimate_password_strength(password):
    """
    Estimate password strength using password length and
    character diversity.

    Returns:
        dict: Estimated entropy and password strength.

    Raises:
        ValueError: If the password is invalid.
    """

    if not isinstance(password, str) or not password:
        raise ValueError("Password must be a non-empty string.")

    character_pool_size = 0

    if any(character in string.ascii_uppercase for character in password):
        character_pool_size += 26

    if any(character in string.ascii_lowercase for character in password):
        character_pool_size += 26

    if any(character in string.digits for character in password):
        character_pool_size += 10

    if any(character in CHARACTER_SETS["symbols"] for character in password):
        character_pool_size += len(CHARACTER_SETS["symbols"])

    entropy = len(password) * math.log2(character_pool_size)

    if entropy < 40:
        strength = "Weak"
    elif entropy < 60:
        strength = "Moderate"
    elif entropy < 80:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "strength": strength,
        "entropy": round(entropy, 2)
    }
