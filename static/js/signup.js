const form = document.getElementById("signup-form");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const confirmInput = document.getElementById("confirm");
const termsInput = document.getElementById("accept-terms");
const toggleButton = document.getElementById("toggle-password");
const submitButton = document.getElementById("submit-button");
const buttonLabel = document.getElementById("button-label");
const clientError = document.getElementById("client-error");
const logoBox = document.getElementById("logo-box");
const strengthBox = document.getElementById("strength");
const strengthFill = document.getElementById("strength-fill");
const strengthLabel = document.getElementById("strength-label");
const matchHint = document.getElementById("match-hint");

const strengthNames = ["Too weak", "Weak", "Okay", "Good", "Strong"];


toggleButton.addEventListener("click", function () {
  if (passwordInput.type === "password") {
    passwordInput.type = "text";
    confirmInput.type = "text";
    toggleButton.textContent = "Hide";
  } else {
    passwordInput.type = "password";
    confirmInput.type = "password";
    toggleButton.textContent = "Show";
  }
});


logoBox.addEventListener("click", function () {
  logoBox.classList.add("spin");
  setTimeout(function () {
    logoBox.classList.remove("spin");
  }, 600);
});


function getStrength(password) {
  let score = 0;
  if (password.length >= 8) score++;
  if (/[A-Za-z]/.test(password) && /\d/.test(password)) score++;
  if (/[^A-Za-z0-9]/.test(password)) score++;
  if (password.length >= 12) score++;
  return score;
}

function updateStrength() {
  const password = passwordInput.value;

  if (password === "") {
    strengthBox.hidden = true;
    return;
  }

  const score = getStrength(password);
  strengthBox.hidden = false;
  strengthFill.style.width = score * 25 + "%";
  strengthFill.className = "strength-fill level-" + score;
  strengthLabel.textContent = strengthNames[score];
}

function updateMatch() {
  if (confirmInput.value === "") {
    matchHint.textContent = "";
    matchHint.className = "hint";
  } else if (confirmInput.value === passwordInput.value) {
    matchHint.textContent = "Passwords match";
    matchHint.className = "hint good";
  } else {
    matchHint.textContent = "Passwords do not match";
    matchHint.className = "hint bad";
  }
}

passwordInput.addEventListener("input", function () {
  updateStrength();
  updateMatch();
});

confirmInput.addEventListener("input", updateMatch);


submitButton.addEventListener("click", function (event) {
  const rect = submitButton.getBoundingClientRect();
  const ripple = document.createElement("span");

  ripple.className = "ripple";
  ripple.style.left = event.clientX - rect.left + "px";
  ripple.style.top = event.clientY - rect.top + "px";

  submitButton.appendChild(ripple);

  setTimeout(function () {
    ripple.remove();
  }, 600);
});


function showProblem(message) {
  clientError.textContent = message;
  clientError.hidden = false;

  form.classList.add("shake");
  setTimeout(function () {
    form.classList.remove("shake");
  }, 400);
}

form.addEventListener("submit", function (event) {
  const email = emailInput.value.trim();
  const password = passwordInput.value;
  const confirm = confirmInput.value;

  if (email === "" || password === "" || confirm === "") {
    event.preventDefault();
    showProblem("Please fill in all the fields.");
    return;
  }

  if (password.length < 8) {
    event.preventDefault();
    showProblem("Password must be at least 8 characters.");
    return;
  }

  if (!/[A-Za-z]/.test(password) || !/\d/.test(password)) {
    event.preventDefault();
    showProblem("Password must contain letters and digits.");
    return;
  }

  if (password !== confirm) {
    event.preventDefault();
    showProblem("Passwords do not match.");
    return;
  }

  if (!termsInput.checked) {
    event.preventDefault();
    showProblem("Please accept the terms to continue.");
    return;
  }

  clientError.hidden = true;
  submitButton.disabled = true;
  submitButton.classList.add("loading");
  buttonLabel.textContent = "Creating account...";
});