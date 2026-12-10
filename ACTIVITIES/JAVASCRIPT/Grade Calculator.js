
let name = prompt("Enter student name:");
let grade = Number(prompt("Enter grade:"));

console.log("Student:", name);
console.log("Grade:", grade);

if (grade >= 90 && grade <= 100) {
    console.log("Remark: Excellent");
} else if (grade >= 85) {
    console.log("Remark: Very Good");
} else if (grade >= 75) {
    console.log("Remark: Passed");
} else if (grade >= 0) {
    console.log("Remark: Failed");
} else {
    console.log("Invalid grade");
}
