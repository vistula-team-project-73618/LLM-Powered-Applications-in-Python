
# Building LLM-Powered Applications in Python

## University Information

- University: Vistula University
- Course: Team Project – IT
- Group: 1
- Presentation Track: Basic (40 minutes)

## Authors and Contributions

| Student | Student ID | GitHub Username | Contribution |
|---|---|---|---|
| Junaid Ayyan Mohammed Abdul | 73618 | vistula-team-project-73618 | Slides 1–14: LLM fundamentals, architecture, Python and APIs |
| Amar Eyvazov | 73087 | Vvistula-team-project-73087 | Slides 15–28: Prompt engineering, chatbot, applications, security and conclusion |

## Project Overview

This presentation explains how Large Language Models (LLMs) can be integrated into Python applications using APIs.

It covers the theoretical foundations of language models, application architecture, prompt engineering and the design of a simple Python study chatbot.

The presentation also discusses security, limitations, testing and responsible AI usage.


## Presentation Links

### GitHub Repository
[https://github.com/vistula-team-project-73618/LLM-Powered-Applications-in-Python](https://github.com/vistula-team-project-73618/LLM-Powered-Applications-in-Python)
### YouTube Recording
[https://www.youtube.com/watch?v=Mhzcah6QbS4](https://www.youtube.com/watch?v=Mhzcah6QbS4)
### PowerPoint Presentation
[https://github.com/vistula-team-project-73618/LLM-Powered-Applications-in-Python/blob/main/presentation.pptx](https://github.com/vistula-team-project-73618/LLM-Powered-Applications-in-Python/blob/main/presentation.pptx)

The presentation contains 28 slides and approximately 45 minutes of AI narration.


## Learning Objectives

- Understand artificial intelligence and Large Language Models.
- Explain tokens, transformers and attention.
- Understand how Python communicates with LLM APIs.
- Understand prompt engineering and conversation history.
- Explore the design of a Python chatbot.
- Identify security risks and limitations of LLM applications.
- Understand basic testing and deployment considerations.

## Presentation Contents

1. Introduction and objectives
2. Artificial intelligence and language models
3. Tokens, transformers and attention
4. Training and inference
5. LLM application architecture
6. Python and APIs
7. Prompt engineering
8. Python study chatbot
9. Real-world applications
10. Retrieval-Augmented Generation (RAG)
11. Security and limitations
12. Testing and deployment
13. Conclusion and references

## Contents and Timestamps

## Video Timestamps

| Timestamp | Topic |
|---|---|
| 00:00 | Building LLM-Powered Applications in Python |
| 01:11 | Introduction and Objectives |
| 02:32 | Why Do LLM Applications Matter? |
| 04:01 | AI, ML, Deep Learning and NLP |
| 05:49 | What Is a Large Language Model? |
| 07:20 | What Can LLMs Do? |
| 08:59 | How Does an LLM Process Text? |
| 10:29 | Transformers and Attention |
| 12:03 | Training Versus Inference |
| 13:38 | Model Versus Application |
| 15:08 | LLM Application Architecture |
| 16:56 | Why Python? |
| 18:37 | What Is an API? |
| 20:10 | How Python Talks to an LLM |
| 21:52 | Prompt Engineering |
| 23:20 | Our Project: A Study Chatbot |
| 24:54 | Chatbot Workflow |
| 26:30 | Python Chatbot Code |
| 29:28 | Our Python Chatbot in Action |
| 31:07 | Improving the Chatbot |
| 32:48 | Real-World Applications |
| 34:28 | Retrieval-Augmented Generation (RAG) |
| 36:17 | Limitations and Challenges |
| 38:01 | Security Risks and Mitigations |
| 40:05 | Testing, Evaluation and Deployment |
| 41:48 | Conclusion and Questions |
| 43:07 | References |
| 44:42 | Thank You |

## Technologies

- Python
- OpenAI Python SDK
- OpenAI Responses API
- JSON
- REST APIs
- Git and GitHub

## Repository Structure

    LLM-Powered-Applications-in-Python/
    ├── README.md
    ├── presentation.pptx
    ├── chatbot.py
    ├── requirements.txt
    └── .gitignore

## Python Chatbot Example

The chatbot is a terminal-based study assistant that uses an LLM to answer student questions.

### Architecture

User → Python Application → OpenAI API → LLM → Response → User

### Features

- Interactive terminal interface
- AI-generated study explanations
- Conversation history
- Empty-input validation
- Input length validation
- API error handling
- Secure API key configuration
- Exit command

The repository includes an extended implementation of the simplified chatbot code shown in the presentation.

## Prerequisites

- Python 3.10 or newer
- Internet connection
- OpenAI API key
- Access to a supported OpenAI model

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/vistula-team-project-73618/LLM-Powered-Applications-in-Python.git
cd LLM-Powered-Applications-in-Python
```

Install the required dependency:

```bash
pip install -r requirements.txt
```

Configure the API key in Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your-api-key"
$env:OPENAI_MODEL="gpt-4.1-mini"
```

For Linux or macOS:

```bash
export OPENAI_API_KEY="your-api-key"
export OPENAI_MODEL="gpt-4.1-mini"
```

The configured model must be available to the API account.

Run the chatbot:

```bash
python chatbot.py
```

Type a question to start a conversation. Type `quit` to exit.

## Example Interaction

**User:** What is an API in simple words?

**Assistant:** An API is a set of rules that allows different software applications to communicate with each other.

This is an illustrative example. Actual responses may vary.

## Testing

The chatbot logic was tested using simulated API responses on a locally recreated version of the source code.

| Test | Result |
|---|---|
| Empty input validation | Passed |
| Long input validation | Passed |
| Simulated response handling | Passed |
| Conversation history | Passed |
| Conversation history limit | Passed |
| API error handling | Passed |
| Quit command | Passed |
| Missing API key detection | Passed |

All eight simulated functional tests were reported as passed.

### Testing Limitations

- Testing was performed using simulated API responses.
- The exact GitHub source file was not independently tested.
- Live OpenAI API execution has not been verified.
- A valid API key and API access are required for live testing.

The chatbot is provided as a supplementary educational example for the Basic Track presentation.

## Security and Limitations

- API keys must never be committed to GitHub.
- AI-generated responses may contain incorrect information.
- Conversation history is limited to control context size.
- Users should avoid entering sensitive personal information.
- Prompt instructions do not replace application-level security.
- Hosted API usage may require billing.
- The example is intended for educational purposes.

## References

1. [OpenAI API Documentation](https://platform.openai.com/docs)
2. [OpenAI Python SDK](https://github.com/openai/openai-python)
3. [Python Documentation](https://docs.python.org/3/)
4. [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
5. [Hugging Face LLM Course](https://huggingface.co/learn/llm-course)
6. [OWASP GenAI Security Project](https://genai.owasp.org/)

## Conclusion

Large Language Models provide powerful language-processing capabilities. Python allows developers to integrate these capabilities into practical software applications.

Reliable LLM applications require good software design, secure configuration, input validation, testing and responsible use of AI.

---

This project was prepared for educational purposes at Vistula University.
