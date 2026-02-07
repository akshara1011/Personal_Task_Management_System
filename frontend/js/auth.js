async function login() {
  await fetch(`${BASE_URL}/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify({
      username: username.value,
      password: password.value
    })
  });
  location.href = "dashboard.html";
}

async function register() {
  await fetch(`${BASE_URL}/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      username: username.value,
      password: password.value
    })
  });
  location.href = "login.html";
}

async function logout() {
  await fetch(`${BASE_URL}/logout`, { credentials: "include" });
  location.href = "login.html";
}

async function loadUser() {
  const res = await fetch("/me", { credentials: "include" });
  if (!res.ok) return;

  const data = await res.json();
  document.getElementById("usernameLabel").textContent = "👤 " + data.username;
}

async function loadUserProfile() {
  const res = await fetch("/me", { credentials: "include" });
  if (!res.ok) return;

  const data = await res.json();
  document.getElementById("profileUsername").textContent = data.username;
}

async function changePassword() {
  const oldPassword = document.getElementById("oldPassword").value;
  const newPassword = document.getElementById("newPassword").value;

  if (!oldPassword || !newPassword) {
    alert("Fill all fields");
    return;
  }

  const res = await fetch("/change-password", {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify({ oldPassword, newPassword })
  });

  if (res.ok) {
    alert("Password updated");
    document.getElementById("oldPassword").value = "";
    document.getElementById("newPassword").value = "";
  } else {
    alert("Password update failed");
  }
}
