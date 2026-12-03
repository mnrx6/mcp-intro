# MCP Servers in Python

## Description

This project is a programming learning assistant built using Python,
FastMCP, Google ADK, and Groq.

The MCP server provides programming topics from a local JSON dataset.
The AI agent uses MCP tools to search for topics, retrieve their
details, and generate helpful study recommendations for students.

## MCP Architecture Summary

MCP stands for Model Context Protocol. It is a standard protocol
that allows AI applications to connect to external tools and data.

- MCP Host: The main application that manages the AI agent and
  its connections.
- MCP Client: Connects to an MCP server, discovers available
  tools, and sends requests.
- MCP Server: Provides tools and resources to connected clients.
- Tools: Functions that clients can request the server to execute.
- Resources: Data that clients can access and read.

An MCP host can connect to multiple servers using a separate
MCP client for each server.

In this project, the agent uses MCP to search for programming
topics and retrieve their details.

A server should expose only the necessary capabilities to reduce
security risks and prevent unnecessary access to data.

## Requirements

- Python 3.10 or higher
- FastMCP 4.2.6
- Google ADK 2.15.1
- LiteLLM 1.112.1
- Python-dotenv 1.2.4
- Groq API Key
- Internet connection for the Groq API

## Setup

Clone the repository:

```bash
git clone https://github.com/mnrx6/mcp-intro.git
cd mcp-intro
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS:

```bash
source .venv/bin/activate
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Groq API key:

```env
GROQ_API_KEY=your_api_key
```

A Groq API key can be obtained from:

https://console.groq.com/keys

Do not share your API key or commit the `.env` file to GitHub.

## Project Structure

```text
mcp-intro/
├── server/
│   ├── __init__.py
│   └── learning_server.py
├── client/
│   ├── __init__.py
│   ├── mcp_client.py
│   └── agent.py
├── data/
│   └── topics.json
├── output/
│   └── sample_agent_response.md
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## How to Run the Server

Run the following command from the project root:

```bash
python server/learning_server.py
```

The server uses the stdio transport to communicate with MCP clients.

The server waits for incoming requests. Press `Ctrl + C` to stop it.

## How to Test the Server

Run the test client:

```bash
python client/mcp_client.py
```

The client automatically starts the MCP server and connects to it.

The following features were tested:

- Starting the MCP server.
- Listing available tools.
- Searching for programming topics.
- Retrieving topic details.
- Listing available resources.
- Reading the topic catalog.
- Searching for an unknown topic.
- Handling searches with no matching results.

Example test output:

```text
Available tools:
search_topics
get_topic_details

Available resources:
topics://catalog
```

Invalid topic example:

```text
{'error': "Topic 'unknown-topic' not found"}
```

A search with no matching topics returns:

```text
[]
```

All these tests were completed successfully.

## How to Run the Agent

Make sure the virtual environment is activated and the Groq API key
is configured in the `.env` file.

Run:

```bash
python client/agent.py
```

Enter a question when prompted.

Example:

```text
I want to study Python decorators. What should I review first?
```

The agent uses Google ADK with LiteLLM to connect to the
GPT-OSS 120B model hosted on Groq.

It connects to the local MCP server through `McpToolset`
using the stdio transport.

The agent searches for a relevant topic and retrieves its
full details before generating an answer.

The response is automatically saved to:

```text
output/sample_agent_response.md
```

## Available Tools

### search_topics

Searches programming topics by title or key concepts.

Input:

- query (string)

Example:

```json
{
    "query": "decorators"
}
```

Returns a list of matching topics containing their IDs,
titles, and summaries.

Returns an empty list if no matching topics are found.

### get_topic_details

Retrieves complete information about a specific programming topic.

Input:

- topic_id (string)

Example:

```json
{
    "topic_id": "python-decorators"
}
```

Returns:

- Topic ID
- Title
- Summary
- Prerequisites
- Key concepts
- Common mistakes
- Practice idea

Returns an error message if the topic ID does not exist.

## Available Resources

### topics://catalog

A read-only resource that provides a list of available
programming topics.

It returns a JSON string containing topic IDs and titles.

Example:

```json
[
    {
        "id": "python-decorators",
        "title": "Python Decorators"
    }
]
```

The resource does not modify the dataset or any files.

## Local Dataset

The programming topics are stored in `data/topics.json`.

The dataset contains five topics:

- Python Decorators
- Python List Comprehensions
- Object-Oriented Programming
- Python Recursion
- Asynchronous Programming

Each topic includes a summary, prerequisites, key concepts,
common mistakes, and a practice idea.

## Third-Party MCP Server Review

### Filesystem MCP Server

The Filesystem MCP Server provides tools for accessing and
managing files and directories.

It is implemented using Node.js and can run locally using
the stdio transport.

Official repository:

https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem

### Available Tools

Some of its tools include:

- `read_text_file`: Reads text files.
- `write_file`: Writes content to files.
- `edit_file`: Modifies existing files.
- `list_directory`: Lists directory contents.
- `search_files`: Searches for files.
- `move_file`: Moves files or directories.
- `create_directory`: Creates directories.

### Permissions and Credentials

The server requires access to the directories specified
in its configuration.

It does not require an API key for local stdio usage.

### Security Risks

Giving the server access to sensitive directories could
expose private files, credentials, or API keys.

Write permissions could also allow unwanted changes to files.

### Safety Measures

- Review the official documentation and source code.
- Only allow access to necessary directories.
- Use read-only access when possible.
- Avoid exposing personal files and credentials.
- Review the available tools before connecting the server
  to an AI agent.

This server was reviewed through its official documentation.
It was not installed or connected to this project.

## Example Output

Example response generated by the agent:

**Recommended topic:** Python Decorators

**Why it is relevant:**

Decorators allow you to extend or modify a function's
behavior without changing its original code.

**Prerequisites:**

- Functions
- Scope
- Closures

**Key concepts:**

- Wrapper functions
- Higher-order functions
- Decorator syntax

**Practice idea:**

Create a decorator that logs function calls.

**Common mistake:**

Forgetting to return the wrapper function from the decorator.

The complete generated response is available in:

`output/sample_agent_response.md`

## Known Limitations

- The dataset contains only five programming topics.
- The search tool uses basic keyword matching.
- The server does not search external sources.
- The agent requires an internet connection and a valid
  Groq API key.
- Conversation sessions are stored temporarily in memory.
- The language model may occasionally add details that
  are not explicitly included in the dataset.
- Each new response replaces the previous sample output file.

## Reflection

### 1. What problem does MCP solve?

MCP provides a standard way for AI applications to connect
to external tools and data without building a separate
integration for every service.

### 2. What is the difference between an MCP tool and an MCP resource?

A tool performs an operation when requested by a client.
A resource provides readable data without requiring an
action that modifies the data.

### 3. What does your MCP server expose?

The server exposes two tools, `search_topics` and
`get_topic_details`, and one read-only resource,
`topics://catalog`.

### 4. How does your agent use the MCP server?

The agent connects through MCP using the stdio transport.

It calls `search_topics` to find a relevant topic and
`get_topic_details` to retrieve the complete information.

The returned information is used to generate a
student-friendly response.

### 5. What should you check before using a third-party MCP server?

I should check the source, available tools, permissions,
required credentials, and possible security risks.

I should also limit its access to the resources it needs.

### 6. What limitation did you observe in your implementation?

The main limitation is that the server depends on a small
local dataset and basic keyword matching.

The AI agent may also add extra details that were not
explicitly provided by the MCP tools.