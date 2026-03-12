# 🔐 Secure Password Generator

A modern, cryptographically-secure password generator with a clean dark-themed GUI.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- **Cryptographic randomness** — uses Python's `secrets` module
- **Adjustable length** — slider from 4 to 64 characters
- **Toggle symbols & numbers** — include or exclude character sets
- **Strength meter** — color-coded Weak / Medium / Strong indicator
- **Copy to clipboard** — one-click copy with confirmation
- **Dark modern UI** — built with [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter)

## Screenshots

| Dark Theme |
|:----------:|
| *Launch the app to see it in action* |

## Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/Password-generator.git
cd Password-generator

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python password_generator.py
```

1. Adjust the **length slider** to set password length (4–64).
2. Toggle **Include Symbols** and **Include Numbers** as needed.
3. Click **Generate Password** to create a new password.
4. Click **Copy** to copy it to your clipboard.

## Project Structure

```
Password-generator/
├── password_generator.py   # Main application
├── requirements.txt        # Python dependencies
├── README.md               # This file
└── LICENSE                  # MIT License
```

## Requirements

- Python 3.10+
- customtkinter ≥ 5.2.0

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
