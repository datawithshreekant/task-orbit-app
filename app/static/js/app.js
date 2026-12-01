const taskInput = document.getElementById("task-input");
const taskForm = document.getElementById("task-form");
const taskList = document.getElementById("task-list");
const viewTasksBtn = document.getElementById("view-tasks-btn");
const hideTasksBtn = document.getElementById("hide-tasks-btn");
const successMessage = document.getElementById("success-message");
const taskFilters = document.querySelector(".task-filters");
const totalTasks = document.getElementById("total-tasks");
const completedTasks = document.getElementById("completed-tasks");
const pendingTasks = document.getElementById("pending-tasks");
const allTasksBtn = document.getElementById("all-tasks-btn");
const pendingTasksBtn = document.getElementById("pending-tasks-btn");
const completedTasksBtn = document.getElementById("completed-tasks-btn");

let currentFilter = "all";

taskList.style.display = "none";
hideTasksBtn.style.display = "none";
taskFilters.style.display = "none";
viewTasksBtn.style.display = "inline-block";

viewTasksBtn.addEventListener("click", function() {
    taskList.style.display = "block";
    viewTasksBtn.style.display = "none";
    hideTasksBtn.style.display = "inline-block";
    taskFilters.style.display = "flex";
    loadTasks();
    });

hideTasksBtn.addEventListener("click", function() {
    taskList.style.display = "none";
    viewTasksBtn.style.display = "inline-block";
    hideTasksBtn.style.display = "none";
    taskFilters.style.display = "none";
    });

allTasksBtn.addEventListener("click", function() {
    currentFilter = "all";
    loadTasks();
});

pendingTasksBtn.addEventListener("click", function() {
    currentFilter = "pending";
    loadTasks();
});

completedTasksBtn.addEventListener("click", function() {
    currentFilter = "completed";
    loadTasks();
});

taskForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const title = taskInput.value.trim();

    if (title === "") {
        successMessage.textContent = "";
        successMessage.classList.remove("success", "error");
        successMessage.textContent = "Task title cannot be empty.";
        successMessage.classList.add("error");
        return;
    }
    successMessage.textContent = "";
    successMessage.classList.remove("success", "error");
    fetch("/api/tasks",{
    method: "POST",
    headers: {
    "Content-Type": "application/json"
    },
    body: JSON.stringify({title: title})      
})
.then(response => {
    if (!response.ok) {
        throw new Error("Failed to create task");
    }
    return response.json();
})
.then (data => {
    
    taskInput.value = "";
    successMessage.textContent = "Task successfully created!";
    successMessage.classList.add("success");
    successMessage.classList.remove("error");
    loadTasks();  
    })
.catch(error => {
    console.error(error);
    successMessage.textContent = "Unable to create task. Please try again."
    successMessage.classList.add("error");
    successMessage.classList.remove("success");
    })
});


function loadTasks () {
    fetch("/api/tasks")
    .then(response => {
    if (!response.ok) {
        throw new Error("Failed to fetch tasks");
    }
    return response.json();
    })
    .then(data => {
    
        const completedCount = data.filter(task => task.completed === true).length;
        const pendingCount = data.filter(task => task.completed === false).length;
        const totalCount = data.length;
        totalTasks.textContent = totalCount;
        completedTasks.textContent = completedCount;
        pendingTasks.textContent = pendingCount;
        taskList.innerHTML = "";


let filteredTasks = data;

if (currentFilter === "pending") {
    filteredTasks = data.filter(task => task.completed === false);
}
else if (currentFilter === "completed") {
    filteredTasks = data.filter(task => task.completed === true);
}

filteredTasks.forEach(task => {
    const taskItem = document.createElement("li");
    taskItem.classList.add("task-item");

    const taskTitle = document.createElement("span");
    taskTitle.textContent = task.title;

    if (task.completed === true) {
    taskTitle.classList.add("completed");
    }

    const statusButton = document.createElement("button");
    statusButton.type = "button";

    statusButton.classList.add("status-button");


    if (task.completed === false) {
        statusButton.textContent = "Mark Complete";
    } else {
        statusButton.textContent = "Mark Pending";
    }
    statusButton.addEventListener("click", function() {
    const newStatus = !task.completed;
    
        
    fetch(`/api/tasks/${task.id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ completed: newStatus })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Failed to update task");
        }
        return response.json();
    })
    .then(data => {
        loadTasks();
    })
    .catch(error => {
        console.error("Error updating task:", error);
    });
});
    const deleteButton = document.createElement("button");
    deleteButton.textContent = "Delete";
    deleteButton.type = "button";

    deleteButton.classList.add("delete-button");

    deleteButton.addEventListener("click", function() {
    const confirmDelete = confirm("Are you sure you want to delete this task?");

    if (!confirmDelete) {
        return;
    }

    fetch(`/api/tasks/${task.id}`, {
        method: "DELETE"
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Failed to delete task");
        }
        return response.json();
    })
    .then(data => {
        loadTasks();
    })
    .catch(error => {
        console.error("Error deleting task:", error);
    });
});

    taskItem.appendChild(taskTitle);
    taskItem.appendChild(statusButton);
    taskItem.appendChild(deleteButton);
    taskList.appendChild(taskItem);
        });           
    })
    .catch(error => {
    console.error("Error loading tasks:", error);
    });
}
loadTasks();

 




















