# AI Autonomous Employee (Bronze Tier)

## Overview
This project implements an AI Autonomous Employee using the Groq API, designed to handle various workplace tasks with minimal human intervention. The Bronze Tier represents the foundational level of autonomous operation, focusing on basic task execution and workflow management.

## Architecture

### Project Structure
```
AI_Employee_Final/
├── ai_agent.py              # Main AI agent implementation
├── cleaner.py              # Project structure maintenance utility
├── Company_Handbook.md.md  # Company policies and procedures
├── Dashboard.md            # Project dashboard and metrics
├── .obsidian/              # Obsidian vault configuration (root only)
├── Inbox/                  # Incoming tasks and requests
├── Needs_Action/           # Tasks requiring attention
├── Done/                   # Completed tasks
├── Logs/                   # Daily activity logs
└── Plans/                  # Strategic plans and documentation
```

### Folder Descriptions
- **Inbox**: Contains incoming tasks and requests awaiting processing
- **Needs_Action**: Items requiring specific action or decision
- **Done**: Completed tasks and processed items
- **Logs**: Daily logs documenting activities and decisions
- **Plans**: Strategic plans and project documentation
- **.obsidian**: Configuration for Obsidian knowledge management

## Features
- Automated task processing using Groq API
- Self-managing workflow system
- Persistent task tracking across sessions
- Knowledge management integration
- Daily activity logging

## Setup
1. Ensure you have Python 3.8+ installed
2. Install required dependencies: `pip install groq`
3. Set up your Groq API key as an environment variable: `GROQ_API_KEY=your_api_key_here`
4. Run the main script: `python ai_agent.py`

## Usage
The AI employee operates continuously, checking the Inbox for new tasks, processing items in Needs_Action, and moving completed items to Done. Daily logs are maintained in the Logs folder.

Run the cleaner script to maintain project structure: `python cleaner.py`

## Dependencies
- Python 3.8+
- Groq API client library
- Standard Python libraries (os, shutil, pathlib)

## License
This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing
Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

## Acknowledgments
- Groq API for providing fast inference capabilities
- Inspired by autonomous agent research and implementation patterns