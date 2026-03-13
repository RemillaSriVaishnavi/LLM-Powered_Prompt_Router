# LLM-Powered Prompt Router

## Overview

This project implements a **Prompt Router AI Service** that intelligently routes user queries to specialized AI expert personas using a Large Language Model (LLM).

Instead of using a single general-purpose prompt, the system first **classifies the user's intent** and then **routes the request to a specialized expert prompt**. This architecture improves response relevance, maintainability, and scalability in AI systems.

The system uses the **Groq API with the Llama 3.1 model** to perform both intent classification and response generation.


## Architecture

The application follows a **two-stage LLM pipeline**:

1. **Intent Classification**

   * The user's message is sent to the LLM to determine the intent.
   * The classifier returns a JSON response containing:

     * `intent`
     * `confidence`

2. **Prompt Routing**

   * Based on the detected intent, the request is routed to a specialized expert persona.
   * The system then generates the final response using a second LLM call.

### Workflow

User Message
     ↓
Intent Classifier (LLM)
     ↓
Intent JSON
     ↓
Prompt Router
     ↓
Expert Persona Prompt
     ↓
Response Generation (LLM)
     ↓
Final Response
     ↓
Logging


## Expert Personas
The router directs queries to one of the following expert prompts:

### Code Expert
Provides production-quality programming guidance with clean, idiomatic code and concise explanations.

### Data Analyst
Analyzes datasets, explains statistical concepts, and recommends data visualizations when appropriate.

### Writing Coach
Reviews writing for clarity and structure and provides suggestions to improve style and tone.

### Career Advisor
Provides practical and actionable career guidance tailored to the user's goals and experience level.


## Technologies Used

* Python 3.10+
* Groq API
* Llama 3.1 LLM
* Docker
* Docker Compose

## Project Structure

```
LLM-Powered_Prompt_Router
│
├── app.py
├── classifier.py
├── router.py
├── prompts.py
├── logger.py
│
├── route_log.jsonl
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
│
├── .env.example
└── README.md
```

### File Descriptions

**app.py**
Main entry point of the application. Handles user interaction and orchestrates the classification and routing process.

**classifier.py**
Implements the intent classification logic using the LLM.

**router.py**
Routes user requests to the appropriate expert persona and generates the final response.

**prompts.py**
Defines the system prompts for each expert persona.

**logger.py**
Logs all interactions in JSON format for monitoring and debugging.

**route_log.jsonl**
Stores logs for each routed request.


## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd LLM-Powered_Prompt_Router
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file using the `.env.example` template.

Example:

```
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.1-8b-instant
```

You can obtain a free API key from the Groq console.


## Running the Application

Start the application with:

```bash
python app.py
```

Example interaction:

```
Prompt Router AI
Type 'exit' to quit

User: how do i sort a list in python

Assistant: You can sort a list in Python using the built-in sorted() function or the list.sort() method.
```

## Running with Docker

### Build and Start the Container

```
docker-compose up
```

### Stop the Container

```
docker-compose down
```

Docker runs the application inside a containerized environment with all dependencies installed.


## Logging

All interactions are logged in the file:

```
route_log.jsonl
```

Each entry contains:

```
intent
confidence
user_message
final_response
```

Example log entry:

```
{"intent":"code","confidence":0.93,"user_message":"how do i sort a list in python","final_response":"You can use the sorted() function..."}
```

## Error Handling

The system includes robust error handling to ensure stability:

* If the LLM returns invalid JSON, the system defaults to `intent = "unclear"`.
* If the intent cannot be determined, the assistant asks the user for clarification.
* Logging ensures all requests are recorded for debugging and monitoring.


## Example Queries

You can test the router with different types of prompts.

Coding:

```
how do i sort a list in python
```

Data analysis:

```
what is the average of these numbers: 12, 45, 23
```

Writing improvement:

```
This paragraph sounds awkward, can you help me improve it?
```

Career advice:

```
How do I prepare for a job interview?
```

## Key Features

* Intent-based prompt routing
* Multi-stage LLM pipeline
* Expert persona prompts
* Structured JSON classification output
* Robust error handling
* Request logging
* Docker containerization


## Conclusion

This project demonstrates how modern AI applications can use **intent classification and prompt routing** to improve response quality and modularity.

By separating intent detection from response generation, the system enables scalable AI architectures that can easily incorporate new expert personas and capabilities.
