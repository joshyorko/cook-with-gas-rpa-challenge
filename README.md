

# Cook With Gas: The RPA Challenge

Welcome to **Cook With Gas**, an RPA (Robotic Process Automation) challenge project that automates the legendary [rpachallenge.com](https://rpachallenge.com/) using Python, Robocorp’s browser automation tools, and Playwright. This repo is hot, fast, and ready to serve up automation with maximum efficiency—no more “works on my machine” drama.

## 🍳 What does it do?

- Downloads an Excel file from rpachallenge.com.
- Reads the records with the help of RPA.Excel.Files.
- Uses Robocorp’s browser library (powered by Playwright) to fill out all challenge entries, lightning-fast.
- Saves a copy of each filled form before submission and screenshots the copies after the timer stops.

## 🚀 Quick Start

### 1. Prerequisites

Install the [RCC release](https://github.com/joshyorko/rcc/releases) pinned in
[`rcc.env`](rcc.env) and put `rcc` on your PATH. The project launcher checks
the version before running RCC. The Prefect flow uses the same launcher.

### 2. Run the Bot

From the project root in a POSIX shell (including the VS Code terminal), run

```sh
./rccw version
./rccw run -t CookingWithGas
```

Running `rcc` directly bypasses the version check.

### 3. See Results

Open `output/log.html` to see each numbered form screenshot and the final
“congratulations” screenshot. The images show the entered values, so review
the report before sharing it.

## 🧑‍💻 Dependencies

[`conda.yaml`](conda.yaml) uses RCC’s uv-native shorthand. `uv-runtime` provides
Python and `uv` installs the PyPI packages listed under `pip:`. RCC manages uv
itself. The robot uses the individual Robocorp Tasks, Browser and Log packages.
[Actions Robot Utils](https://github.com/joshyorko/actions/tree/community/robot-utils)
reports progress through Robocorp Log. The task suppresses variable tracing
while it processes workbook rows.

## 🔥 How it Works

- The main logic is in `tasks.py`, where the bot:
  - Downloads the challenge Excel file.
  - Reads the data.
  - Starts the challenge and submits every row in one Playwright browser call.
  - Embeds screenshots of the filled forms and final score in the run log.

- Orchestrated by Prefect Flows in `main.py` for easy management.

## 📚 Learn More

- [Robocorp Documentation](https://robocorp.com/docs)
- [Robocorp Portal: More Examples](https://robocorp.com/portal)
- [rpaframework on GitHub](https://github.com/robocorp/rpaframework)

---

Let me know if you want this saved to your README.md, or if you’d like the copy tweaked!
