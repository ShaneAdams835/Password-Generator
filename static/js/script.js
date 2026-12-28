
const lengthSlider = document.getElementById("password-length");
const lengthValue = document.getElementById("length-value");

const generateButton = document.getElementById("generate-btn");
const copyButton = document.getElementById("copy-btn");

const passwordOutput = document.getElementById("password-output");
const message = document.getElementById("message");

// Password strength elements
const strengthSection = document.getElementById("strength-section");
const strengthLabel = document.getElementById("strength-label");
const strengthEntropy = document.getElementById("strength-entropy");

const characterOptions = {
    uppercase: document.getElementById("uppercase"),
    lowercase: document.getElementById("lowercase"),
    numbers: document.getElementById("numbers"),
    symbols: document.getElementById("symbols")
};


// Reset the password strength indicator.
function resetStrengthIndicator() {
    strengthSection.hidden = true;

    strengthSection.classList.remove(
        "strength-weak",
        "strength-moderate",
        "strength-strong",
        "strength-very-strong"
    );

    strengthLabel.textContent = "";
    strengthEntropy.textContent = "";
}


// Display password strength information.
function displayStrengthIndicator(strength, entropy) {
    const strengthClass = `strength-${strength.toLowerCase().replace(/\s+/g, "-")}`;

    strengthSection.classList.remove(
        "strength-weak",
        "strength-moderate",
        "strength-strong",
        "strength-very-strong"
    );

    strengthSection.classList.add(strengthClass);

    strengthLabel.textContent = strength;
    strengthEntropy.textContent = `Estimated entropy: ${entropy} bits`;

    strengthSection.hidden = false;
}


// Update the displayed password length.
lengthSlider.addEventListener("input", () => {
    lengthValue.textContent = lengthSlider.value;
    message.textContent = "";
    message.className = "";
});


// Display messages to the user.
function displayMessage(text, type) {
    message.textContent = text;
    message.className = type;
}


// Generate password.
generateButton.addEventListener("click", async () => {

    const options = {};

    for (const category in characterOptions) {
        options[category] = characterOptions[category].checked;
    }

    if (!Object.values(options).some(selected => selected)) {
        passwordOutput.value = "";
        copyButton.disabled = true;
        resetStrengthIndicator();

        displayMessage(
            "Please select at least one character category.",
            "error"
        );

        return;
    }

    passwordOutput.value = "";
    copyButton.disabled = true;
    resetStrengthIndicator();

    generateButton.disabled = true;
    generateButton.textContent = "Generating...";

    try {

        const response = await fetch("/generate", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                length: Number(lengthSlider.value),
                options: options
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to generate password.");
        }

        passwordOutput.value = result.password;
        copyButton.disabled = false;

        // Display password strength information.
        displayStrengthIndicator(
            result.strength,
            result.entropy
        );

        displayMessage("Password generated successfully!", "success");

    } catch (error) {

        passwordOutput.value = "";
        copyButton.disabled = true;
        resetStrengthIndicator();

        displayMessage(error.message, "error");

    } finally {

        generateButton.disabled = false;
        generateButton.textContent = "Generate Password";

    }
});


// Copy generated password.
copyButton.addEventListener("click", async () => {

    if (!passwordOutput.value) {
        return;
    }

    try {

        await navigator.clipboard.writeText(passwordOutput.value);

        displayMessage("Password copied successfully!", "success");

    } catch (error) {

        displayMessage("Unable to copy password.", "error");

    }

});
