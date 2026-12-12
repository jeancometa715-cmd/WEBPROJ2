
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function ask(question) {
    return new Promise(resolve => {
        rl.question(question, resolve);
    });
}

const questions = [
    {
        question: "What does HTML stand for?",
        choices: [
            "A. Hyper Text Markup Language",
            "B. High Text Machine Language",
            "C. Hyper Tool Multi Language",
            "D. Home Text Markup Language"
        ],
        answer: "A"
    },
    {
        question: "Which language is used for styling web pages?",
        choices: [
            "A. Python",
            "B. CSS",
            "C. Java",
            "D. SQL"
        ],
        answer: "B"
    },
    {
        question: "Which keyword declares a variable in JavaScript?",
        choices: [
            "A. print",
            "B. define",
            "C. let",
            "D. echo"
        ],
        answer: "C"
    },
    {
        question: "Which symbol is used for single-line comments in JavaScript?",
        choices: [
            "A. //",
            "B. ##",
            "C. <!--",
            "D. **"
        ],
        answer: "A"
    },
    {
        question: "Which method displays output in the console?",
        choices: [
            "A. console.input()",
            "B. console.log()",
            "C. console.read()",
            "D. console.write()"
        ],
        answer: "B"
    }
];

async function startQuiz() {
    let score = 0;

    console.log("\n===== QUIZ MANAGEMENT SYSTEM =====");

    const player = await ask("Enter your name: ");

    console.log(`\nWelcome, ${player}!`);
    console.log("Answer the following questions.\n");

    for (let i = 0; i < questions.length; i++) {
        const current = questions[i];

        console.log(`Question ${i + 1}: ${current.question}`);

        current.choices.forEach(choice => {
            console.log(choice);
        });

        let answer;

        do {
            answer = (await ask("Your answer (A-D): "))
                .trim()
                .toUpperCase();

            if (!["A", "B", "C", "D"].includes(answer)) {
                console.log("Please enter A, B, C, or D.");
            }
        } while (!["A", "B", "C", "D"].includes(answer));

        if (answer === current.answer) {
            console.log("Correct!\n");
            score++;
        } else {
            console.log(
                `Incorrect! The correct answer is ${current.answer}.\n`
            );
        }
    }

    const percentage = (score / questions.length) * 100;

    console.log("\n===== QUIZ RESULTS =====");
    console.log(`Player: ${player}`);
    console.log(`Total Questions: ${questions.length}`);
    console.log(`Correct Answers: ${score}`);
    console.log(`Wrong Answers: ${questions.length - score}`);
    console.log(`Final Score: ${percentage}%`);

    if (percentage >= 80) {
        console.log("Result: Excellent!");
    } else if (percentage >= 60) {
        console.log("Result: Good job!");
    } else {
        console.log("Result: Keep practicing!");
    }
}

async function menu() {
    let choice;

    do {
        console.log("\n===== MAIN MENU =====");
        console.log("1. Start Quiz");
        console.log("2. Exit");

        choice = await ask("Choose an option: ");

        if (choice === "1") {
            await startQuiz();
        } else if (choice === "2") {
            console.log("Thank you for using the Quiz System!");
        } else {
            console.log("Invalid choice.");
        }

    } while (choice !== "2");

    rl.close();
}

menu();
