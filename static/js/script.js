
const lengthSlider = document.getElementById("password-length");
const lengthValue = document.getElementById("length-value");

const generateButton = document.getElementById("generate-btn");
const copyButton = document.getElementById("copy-btn");

const passwordOutput = document.getElementById("password-output");
const message = document.getElementById("message");

const characterOptions = {
    uppercase: document.getElementById("uppercase"),
    lowercase: document.getElementById("lowercase"),
    numbers: document.getElementById("numbers"),
    symbols: document.getElementById("symbols")
};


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

        displayMessage(
            "Please select at least one character category.",
            "error"
        );

        return;
    }
    passwordOutput.value = "";
    generateButton.disabled = true;
    generateButton.textContent = "Generating...";
    copyButton.disabled = true;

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

        displayMessage("Password generated successfully!", "success");

    } catch (error) {

        passwordOutput.value = "";
        copyButton.disabled = true;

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

