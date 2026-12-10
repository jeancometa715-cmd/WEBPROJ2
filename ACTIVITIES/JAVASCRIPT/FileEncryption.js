
const crypto = require("crypto");
const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

function encryptText(text, password) {
    const salt = crypto.randomBytes(16);
    const iv = crypto.randomBytes(12);

    const key = crypto.scryptSync(password, salt, 32);

    const cipher = crypto.createCipheriv("aes-256-gcm", key, iv);

    let encrypted = cipher.update(text, "utf8", "hex");
    encrypted += cipher.final("hex");

    const authTag = cipher.getAuthTag().toString("hex");

    return [
        salt.toString("hex"),
        iv.toString("hex"),
        authTag,
        encrypted
    ].join(":");
}

function decryptText(encryptedData, password) {
    const parts = encryptedData.split(":");

    if (parts.length !== 4) {
        throw new Error("Invalid encrypted data.");
    }

    const salt = Buffer.from(parts[0], "hex");
    const iv = Buffer.from(parts[1], "hex");
    const authTag = Buffer.from(parts[2], "hex");
    const encrypted = parts[3];

    const key = crypto.scryptSync(password, salt, 32);

    const decipher = crypto.createDecipheriv(
        "aes-256-gcm",
        key,
        iv
    );

    decipher.setAuthTag(authTag);

    let decrypted = decipher.update(encrypted, "hex", "utf8");
    decrypted += decipher.final("utf8");

    return decrypted;
}

function menu() {
    console.log("\n===== FILE ENCRYPTION UTILITY =====");
    console.log("1. Encrypt Text");
    console.log("2. Decrypt Text");
    console.log("3. Exit");

    rl.question("Choose an option: ", choice => {
        if (choice === "1") {
            rl.question("Enter text: ", text => {
                rl.question("Enter password: ", password => {
                    if (!text || !password) {
                        console.log("Text and password are required.");
                    } else {
                        const result = encryptText(text, password);
                        console.log("\nEncrypted Text:");
                        console.log(result);
                    }
                    menu();
                });
            });

        } else if (choice === "2") {
            rl.question("Enter encrypted text: ", encrypted => {
                rl.question("Enter password: ", password => {
                    try {
                        const result = decryptText(encrypted, password);
                        console.log("\nDecrypted Text:");
                        console.log(result);
                    } catch (error) {
                        console.log("Decryption failed. Check your password and data.");
                    }
                    menu();
                });
            });

        } else if (choice === "3") {
            console.log("Thank you for using the application!");
            rl.close();

        } else {
            console.log("Invalid choice.");
            menu();
        }
    });
}

menu();
