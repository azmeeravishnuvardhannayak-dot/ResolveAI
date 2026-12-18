# ResolveAI

AI-powered IT Support Agent with Persistent Memory.

Developed for **HackwithHyderabad 4.0**.

## Problem Statement

Traditional IT support systems forget previous incidents,
forcing users to repeatedly explain their technical problems.

## Proposed Solution

ResolveAI uses Google Gemini and Hindsight Cloud to provide
personalized troubleshooting based on previous incidents
and successful solutions.

## Features

- AI-powered technical support
- Persistent memory across conversations
- Previous incident retrieval
- Personalized troubleshooting
- Recalled memories dashboard
- New conversation functionality

## Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Frontend | Streamlit |
| AI Engine | Google Gemini |
| Memory Engine | Hindsight Cloud |
| Documentation | Band AI Desktop |

## Architecture

User → Streamlit → Hindsight Recall → Gemini → Response
                  → Hindsight Retain

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and configure:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.8-flash
HINDSIGHT_API_KEY=your_hindsight_api_key
HINDSIGHT_API_URL=https://api.hindsight.ai
HINDSIGHT_BANK_ID=your_bank_id
```

Run the application:

```bash
python -m streamlit run app.py
```

## Hindsight Integration

- Retain: Stores technical problems and responses.
- Recall: Retrieves relevant previous experiences.
- Context: Supplies retrieved memories to Gemini.
- Visualization: Displays memories in the sidebar.

## Testing

ResolveAI successfully recalled a previous Lenovo laptop
Wi-Fi issue and its confirmed solution across conversations.
The demonstration displayed seven retrieved memories.

## Band AI Desktop

Band AI Desktop's Express Author agent was used to generate,
review and validate project documentation.

## Limitations

This is a locally tested hackathon prototype.
It uses a shared memory bank without separate user isolation.
AI-generated troubleshooting requires human verification.

## Future Enhancements

- User authentication
- Separate memory banks for users
- Automatic incident categorization
- Incident tracking dashboard
- Cloud deployment
- Automated testing