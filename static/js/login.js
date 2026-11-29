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


const defaultLabel = buttonLabel.textContent;
const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;


function showProblem(message) {
  clientError.textContent = message;
  clientError.hidden = false;

  form.classList.add("shake");
  setTimeout(function () {
    form.classList.remove("shake");
  }, 400);
}

function setLoading(isLoading) {
  submitButton.disabled = isLoading;
  submitButton.classList.toggle("loading", isLoading);
  buttonLabel.textContent = isLoading ? "Logging in..." : defaultLabel;
}

function firstError(errors) {
  if (errors.csrf_token) {
    return "Your session expired. Please refresh the page and try again.";
  }
  for (const field in errors) {
    if (errors[field].length > 0) {
      return errors[field][0];
    }
  }
  return "Something went wrong. Please try again.";
}


form.addEventListener("submit", function (event) {
  event.preventDefault();

  const email = emailInput.value.trim();
  const password = passwordInput.value;

  if (email === "" || password === "") {
    showProblem("Please enter your email and password.");
    return;
  }

  if (!emailPattern.test(email)) {
    showProblem("Please enter a valid email.");
    return;
  }

  clientError.hidden = true;
  setLoading(true);

  fetch(form.action, {
    method: "POST",
    body: new FormData(form),
    headers: { "X-Requested-With": "XMLHttpRequest" },
  })
    .then(function (response) {
      return response.json();
    })
    .then(function (data) {
      if (data.ok) {
        window.location.href = data.redirect;
        return;
      }
      setLoading(false);
      showProblem(firstError(data.errors || {}));
    })
    .catch(function () {
      setLoading(false);
      showProblem("Could not reach the server. Please try again.");
    });
});
