const form = document.getElementById("login-form");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");
const toggleButton = document.getElementById("toggle-password");
const submitButton = document.getElementById("submit-button");
const buttonLabel = document.getElementById("button-label");
const clientError = document.getElementById("client-error");
const logoBox = document.getElementById("logo-box");


toggleButton.addEventListener("click", function () {
  if (passwordInput.type === "password") {
    passwordInput.type = "text";
    toggleButton.textContent = "Hide";
  } else {
    passwordInput.type = "password";
    toggleButton.textContent = "Show";
  }
});


logoBox.addEventListener("click", function () {
  logoBox.classList.add("spin");
  setTimeout(function () {
    logoBox.classList.remove("spin");
  }, 600);
});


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


form.addEventListener("submit", function (event) {
  const email = emailInput.value.trim();
  const password = passwordInput.value;

  if (email === "" || password === "") {
    event.preventDefault();
    clientError.textContent = "Please enter your email and password.";
    clientError.hidden = false;

    form.classList.add("shake");
    setTimeout(function () {
      form.classList.remove("shake");
    }, 400);
    return;
  }

  clientError.hidden = true;
  submitButton.disabled = true;
  submitButton.classList.add("loading");
  buttonLabel.textContent = "Logging in...";
});
