let currentCategory = "Inbox";
let editId = null;

// ---------- DARK MODE ----------
function toggleDarkMode() {
  document.body.classList.toggle("dark");
  localStorage.setItem(
    "darkMode",
    document.body.classList.contains("dark")
  );
}

// Load dark mode preference
if (localStorage.getItem("darkMode") === "true") {
  document.body.classList.add("dark");
}

/* ---------- SIDEBAR FILTER ---------- */
document.querySelectorAll("#categoryList li").forEach(item => {
  item.addEventListener("click", () => {
    document.querySelectorAll("#categoryList li")
      .forEach(li => li.classList.remove("active"));

    item.classList.add("active");
    currentCategory = item.dataset.category;
    loadTasks();
  });
});
if (task.completed) {
  li.classList.add("completed");
}

/* ---------- LOAD TASKS ---------- */
async function loadTasks() {
  const res = await fetch("/tasks", { credentials: "include" });
  if (!res.ok) return;

  const tasks = await res.json();
  const list = document.getElementById("taskList");
  list.innerHTML = "";

  const filteredTasks = tasks.filter(task => {
    if (currentCategory === "Completed") {
      return task.completed === true;
    }
    return task.category === currentCategory && task.completed === false;
  });

  filteredTasks.forEach(task => {
    const li = document.createElement("li");

    li.innerHTML = `
      <input type="checkbox" ${task.completed ? "checked" : ""}>
      <strong>${task.title}</strong>
      <div>${task.description || ""}</div>
      <button class="edit-btn">Edit</button>
      <button class="delete-btn">Delete</button>
    `;

    li.querySelector("input").onchange = () => toggleComplete(task.id);
    li.querySelector(".edit-btn").onclick = () => startEdit(task);
    li.querySelector(".delete-btn").onclick = () => deleteTask(task.id);

    list.appendChild(li);
  });
}

/* ---------- ADD / UPDATE ---------- */
async function addOrUpdateTask() {
  const titleEl = document.getElementById("title");
  const descEl = document.getElementById("description");

  const title = titleEl.value.trim();
  const description = descEl.value.trim();
  if (!title) return;

  const method = editId ? "PUT" : "POST";
  const url = editId ? `/tasks/${editId}` : "/tasks";

  await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    credentials: "include",
    body: JSON.stringify({
      title,
      description,
      category: currentCategory
    })
  });

  editId = null;
  titleEl.value = "";
  descEl.value = "";
  document.getElementById("addBtn").innerText = "Add";

  loadTasks();
}

/* ---------- EDIT ---------- */
function startEdit(task) {
  editId = task.id;
  document.getElementById("title").value = task.title;
  document.getElementById("description").value = task.description || "";
  document.getElementById("addBtn").innerText = "Update";
}

/* ---------- DELETE ---------- */
async function deleteTask(id) {
  await fetch(`/tasks/${id}`, {
    method: "DELETE",
    credentials: "include"
  });
  loadTasks();
}

/* ---------- COMPLETE ---------- */
async function toggleComplete(id) {
  await fetch(`/tasks/${id}/complete`, {
    method: "PUT",
    credentials: "include"
  });
  loadTasks();
}
