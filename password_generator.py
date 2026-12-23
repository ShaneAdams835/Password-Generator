
import secrets
import string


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
