function changeBackground() {
    const colors = ["#f0d22cff", "#f385aaff", "#bff7c4ff", "#f377d4ff"];
    const color = colors[Math.floor(Math.random() * colors.length)];
    document.body.style.backgroundColor = color;
}

function submitForm() {
    document.getElementById("message").textContent = "Thank you! We'll get back to you soon.";
    return false; // Prevent real form submission
}
