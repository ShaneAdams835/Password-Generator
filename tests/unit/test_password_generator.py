
import pytest
import string

from password_generator import (
    generate_password,
    validate_password_options,
    MIN_PASSWORD_LENGTH,
    MAX_PASSWORD_LENGTH,
    CHARACTER_SETS
)


# Default test configuration
ALL_OPTIONS_ENABLED = {
    "uppercase": True,
    "lowercase": True,
    "numbers": True,
    "symbols": True
}


# --------------------------------------------------
# 1. Positive Test Cases
# --------------------------------------------------

@pytest.mark.parametrize("length", [8, 12, 20, 32, 64])
def test_generate_password_with_valid_length(length):
    password = generate_password(length, ALL_OPTIONS_ENABLED)

    assert len(password) == length


def test_generate_password_returns_string():
    password = generate_password(12, ALL_OPTIONS_ENABLED)

    assert isinstance(password, str)


# --------------------------------------------------
# 2. Boundary Value Analysis
# --------------------------------------------------

@pytest.mark.parametrize(
    "length",
    [MIN_PASSWORD_LENGTH, MAX_PASSWORD_LENGTH]
)
def test_generate_password_at_valid_boundaries(length):
    password = generate_password(length, ALL_OPTIONS_ENABLED)

    assert len(password) == length


@pytest.mark.parametrize(
    "length",
    [MIN_PASSWORD_LENGTH - 1, MAX_PASSWORD_LENGTH + 1]
)
def test_generate_password_outside_valid_boundaries(length):
    with pytest.raises(ValueError):
        generate_password(length, ALL_OPTIONS_ENABLED)


# --------------------------------------------------
# 3. Character Category Validation
# --------------------------------------------------

@pytest.mark.parametrize(
    "category, expected_characters",
    [
        ("uppercase", string.ascii_uppercase),
        ("lowercase", string.ascii_lowercase),
        ("numbers", string.digits),
        ("symbols", CHARACTER_SETS["symbols"])
    ]
)
def test_password_contains_selected_character_category(
    category, expected_characters
):
    options = {
        "uppercase": False,
        "lowercase": False,
        "numbers": False,
        "symbols": False
    }

    options[category] = True

    password = generate_password(12, options)

    assert any(char in expected_characters for char in password)


@pytest.mark.parametrize(
    "category",
    ["uppercase", "lowercase", "numbers", "symbols"]
)
def test_password_excludes_unselected_character_categories(category):
    options = {
        "uppercase": True,
        "lowercase": True,
        "numbers": True,
        "symbols": True
    }

    options[category] = False

    password = generate_password(20, options)

    for character in password:
        assert any(
            character in CHARACTER_SETS[selected_category]
            for selected_category, selected in options.items()
            if selected
        )


def test_password_contains_every_selected_category():
    password = generate_password(20, ALL_OPTIONS_ENABLED)

    for category, characters in CHARACTER_SETS.items():
        assert any(char in characters for char in password)


# --------------------------------------------------
# 4. Negative Test Cases - Password Length
# --------------------------------------------------

@pytest.mark.parametrize(
    "invalid_length",
    [0, -1, 7, 65, 100]
)
def test_reject_invalid_password_length(invalid_length):
    with pytest.raises(ValueError):
        validate_password_options(invalid_length, ALL_OPTIONS_ENABLED)


@pytest.mark.parametrize(
    "invalid_length",
    [12.5, "12", None, True]
)
def test_reject_non_integer_password_length(invalid_length):
    with pytest.raises(ValueError):
        validate_password_options(invalid_length, ALL_OPTIONS_ENABLED)


# --------------------------------------------------
# 5. Negative Test Cases - Character Options
# --------------------------------------------------

def test_reject_when_all_character_categories_are_disabled():
    options = {
        "uppercase": False,
        "lowercase": False,
        "numbers": False,
        "symbols": False
    }

    with pytest.raises(ValueError):
        generate_password(12, options)


@pytest.mark.parametrize(
    "invalid_options",
    [
        None,
        "uppercase",
        [],
        ["uppercase", "numbers"]
    ]
)
def test_reject_invalid_options_type(invalid_options):
    with pytest.raises(ValueError):
        validate_password_options(12, invalid_options)


def test_reject_missing_character_category():
    options = {
        "uppercase": True,
        "lowercase": True,
        "numbers": True
    }

    with pytest.raises(ValueError):
        generate_password(12, options)


def test_reject_unknown_character_category():
    options = {
        "uppercase": True,
        "lowercase": True,
        "numbers": True,
        "symbols": True,
        "emojis": True
    }

    with pytest.raises(ValueError):
        generate_password(12, options)


@pytest.mark.parametrize(
    "invalid_value",
    ["yes", 1, None, 0]
)
def test_reject_non_boolean_character_selection(invalid_value):
    options = ALL_OPTIONS_ENABLED.copy()
    options["uppercase"] = invalid_value

    with pytest.raises(ValueError):
        generate_password(12, options)
