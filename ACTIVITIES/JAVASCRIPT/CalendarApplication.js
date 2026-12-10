
const fs = require("fs");
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

const FILE = "calendar_events.json";

let events = [];

if (fs.existsSync(FILE)) {
    try {
        events = JSON.parse(fs.readFileSync(FILE, "utf8"));
    } catch {
        events = [];
    }
}

function saveEvents() {
    fs.writeFileSync(FILE, JSON.stringify(events, null, 4));
}

function displayCalendar() {
    console.log("\n===== CALENDAR APPLICATION =====");

    rl.question("Enter year: ", yearInput => {
        rl.question("Enter month (1-12): ", monthInput => {
            const year = Number(yearInput);
            const month = Number(monthInput);

            if (
                !Number.isInteger(year) ||
                !Number.isInteger(month) ||
                year < 1 ||
                month < 1 ||
                month > 12
            ) {
                console.log("Invalid year or month.");
                menu();
                return;
            }

            const date = new Date(year, month - 1, 1);
            const days = new Date(year, month, 0).getDate();

            console.log("\n" + date.toLocaleString("en-US", {
                month: "long",
                year: "numeric"
            }));

            console.log("Sun Mon Tue Wed Thu Fri Sat");

            let calendar = "    ".repeat(date.getDay());

            for (let day = 1; day <= days; day++) {
                calendar += String(day).padStart(3, " ") + " ";

                if (new Date(year, month - 1, day).getDay() === 6) {
                    console.log(calendar);
                    calendar = "";
                }
            }

            if (calendar) {
                console.log(calendar);
            }

            menu();
        });
    });
}

function addEvent() {
    rl.question("Enter event title: ", title => {
        rl.question("Enter event date (YYYY-MM-DD): ", date => {
            if (!title.trim() || !/^\d{4}-\d{2}-\d{2}$/.test(date)) {
                console.log("Invalid title or date format.");
                menu();
                return;
            }

            const parsedDate = new Date(date + "T00:00:00");

            if (
                Number.isNaN(parsedDate.getTime()) ||
                parsedDate.toISOString().slice(0, 10) !== date
            ) {
                console.log("Invalid calendar date.");
                menu();
                return;
            }

            events.push({
                id: Date.now(),
                title: title.trim(),
                date: date
            });

            saveEvents();

            console.log("Event added successfully!");
            menu();
        });
    });
}

function viewEvents() {
    console.log("\n===== SAVED EVENTS =====");

    if (events.length === 0) {
        console.log("No events found.");
    } else {
        events.forEach((event, index) => {
            console.log(
                `${index + 1}. ${event.title} - ${event.date}`
            );
        });
    }

    menu();
}

function deleteEvent() {
    viewEventsForDeletion();
}

function viewEventsForDeletion() {
    if (events.length === 0) {
        console.log("No events to delete.");
        menu();
        return;
    }

    events.forEach((event, index) => {
        console.log(`${index + 1}. ${event.title} - ${event.date}`);
    });

    rl.question("Enter event number to delete: ", answer => {
        const index = Number(answer) - 1;

        if (
            !Number.isInteger(Number(answer)) ||
            index < 0 ||
            index >= events.length
        ) {
            console.log("Invalid event number.");
        } else {
            events.splice(index, 1);
            saveEvents();
            console.log("Event deleted successfully!");
        }

        menu();
    });
}

function menu() {
    console.log("\n===== MAIN MENU =====");
    console.log("1. Display Calendar");
    console.log("2. Add Event");
    console.log("3. View Events");
    console.log("4. Delete Event");
    console.log("5. Exit");

    rl.question("Choose an option: ", choice => {
        switch (choice) {
            case "1":
                displayCalendar();
                break;
            case "2":
                addEvent();
                break;
            case "3":
                viewEvents();
                break;
            case "4":
                deleteEvent();
                break;
            case "5":
                console.log("Thank you for using Calendar Application!");
                rl.close();
                break;
            default:
                console.log("Invalid choice.");
                menu();
        }
    });
}

menu();
