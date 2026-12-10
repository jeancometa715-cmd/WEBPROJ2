
let tasks = [];

function addTask(task) {
    tasks.push({ name: task, completed: false });
}

function completeTask(index) {
    if (tasks[index]) {
        tasks[index].completed = true;
    }
}

function showTasks() {
    console.log("===== MY TASKS =====");

    tasks.forEach((task, index) => {
        console.log(
            `${index + 1}. ${task.name} - ${task.completed ? "Done" : "Pending"}`
        );
    });
}

addTask("Study JavaScript");
addTask("Finish assignment");
addTask("Commit to GitHub");

completeTask(0);
showTasks();
