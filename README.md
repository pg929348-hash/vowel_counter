🔤 Python Vowel Counter

A lightweight, beginner-friendly command-line tool written in Python that counts the total number of vowels in any given word or phrase! 🚀

📖 Table of Contents

• ✨ Features
• 🧠 How It Works
• 🛠️ Prerequisites
• 💻 Usage & Examples
• 🚀 Future Improvements
• 🤝 Contributing
• 📝 License

✨ Features

• 🔠 Case-Insensitive Detection: Accurately counts both uppercase (A, E, I, O, U) and lowercase (a, e, i, o, u) vowels.
• ⚡ Fast & Lightweight: Runs with zero external libraries or third-party dependencies.
• 💬 Multi-Word Support: Works seamlessly on single words, full sentences, and mixed alphanumeric strings.
• 👶 Beginner Friendly: Clean, readable logic ideal for anyone learning Python loops and conditionals.

🧠 How It Works

The program follows a straightforward three-step logic:
1. Initialize Counter: Sets count_vowel = 0 to keep track of matches.
2. Iterate Through Input: Uses a for loop to inspect every character in the user's input string one by one.
3. Check & Increment: Checks if the character exists inside "aeiouAEIOU". If it matches, count_vowel increases by 1, and the final total is printed to the console.

🛠️ Prerequisites

Before running this script, make sure you have:
• Python 3.x installed on your machine.
• A terminal or command prompt (Command Prompt, PowerShell, Terminal, or VS Code integrated terminal).

💻 Usage & Examples

Once you run the script, enter any word or sentence when prompted:

Example 1: Single Word

text
enter the word: programming
3
(Vowels found: o, a, i)

Example 2: Uppercase & Mixed Case

text
enter the word: Education
5
(Vowels found: E, u, a, i, o)

Example 3: Full Sentence

text
enter the word: Hello World!
3
(Vowels found: e, o, o)


🚀 Future Improvements

Here are a few ideas planned for future updates:
• 📊 Show a breakdown of how many times each individual vowel (a, e, i, o, u) appears.
• 🔢 Also count consonants, digits, and spaces.
• 🔄 Add a loop so users can check multiple words without restarting the script.
• 🖥️ Build a simple GUI version using Tkinter.

🤝 Contributing

Contributions, issues, and feature requests are welcome!
1. Fork the project.
2. Create your feature branch (git checkout -b feature/AmazingFeature).
3. Commit your changes (git commit -m 'Add some AmazingFeature').
4. Push to the branch (git push origin feature/AmazingFeature).
5. Open a Pull Request.

📝 License

This project is open-source and available under the MIT License.
Made with ❤️ and 🐍 Python!
