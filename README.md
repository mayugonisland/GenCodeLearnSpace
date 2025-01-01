# GenCodeLearnSpace
A lightweight, open‑source CLI tool that helps developers quickly generate boilerplate code snippets for common programming tasks. Ideal for learners who want to explore patterns, APIs, and best practices without boilerplate overhead.

## Features
- Generate ready‑to‑run code templates for Python, JavaScript, and Go.
- Interactive prompts guide you through selecting language, pattern, and options.
- Outputs to console or saves to a file with a single command.
- Extensible: add new templates by editing the `templates/` directory.

## Installation
```bash
# Clone the repository
git clone https://github.com/yourname/GenCodeLearnSpace.git
cd GenCodeLearnSpace

# Install required dependencies
pip install -r requirements.txt
```

## Usage
```bash
# Show help
python main.py --help

# Generate a Python Flask API starter
python main.py generate --lang python --template flask-api

# Save output to a file
python main.py generate --lang js --template express-server --output server.js
```

## Contributing
Feel free to open issues or submit pull requests. New templates are welcomed—just follow the JSON schema in `templates/`.