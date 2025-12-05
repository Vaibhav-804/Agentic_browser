# Agentic Browser

A LangChain-powered search agent that intelligently queries Wikipedia, Arxiv, and DuckDuckGo to answer questions. Built with Streamlit for an interactive chat interface.

## Features

- Multi-source search using LangChain agents
- Wikipedia integration for encyclopedic knowledge
- Arxiv search for academic papers
- DuckDuckGo web search for current information
- Streaming responses with Llama 3.3 70B via Groq
- Interactive chat interface with conversation history
- Real-time agent thought process display

## Quick Start

### Prerequisites

- Python 3.10+
- [Groq API key](https://console.groq.com/)

### Installation

```bash
# Clone repository
git clone https://github.com/Vaibhav-804/Agentic_browser.git
cd Agentic_browser

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

## Usage

1. Launch the application
2. Enter your Groq API key in the sidebar
3. Type your question in the chat input
4. Watch the agent select appropriate tools and generate answers

### Example Queries

```
"What is machine learning?"
"Find recent papers on transformer architectures"
"Who won the Nobel Prize in Physics in 2023?"
"Explain quantum computing"
```

## Tech Stack

- **LLM**: Llama 3.3 70B (Groq)
- **Framework**: LangChain 0.3.x
- **Agent Type**: Zero-shot ReAct
- **UI**: Streamlit
- **Search Tools**: 
  - Wikipedia API
  - Arxiv API
  - DuckDuckGo Search

## Architecture

```
User Query
    ↓
LangChain Agent (ReAct)
    ↓
Tool Selection:
├── Wikipedia (encyclopedic facts)
├── Arxiv (academic papers)
└── DuckDuckGo (web search)
    ↓
Llama 3.3 70B (synthesis)
    ↓
Streamed Response
```

## Configuration

The agent automatically:
- Selects the most appropriate tool for each query
- Chains multiple tools if needed
- Displays reasoning steps in real-time
- Maintains conversation context

## Development

### Running Locally

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set API key (optional)
export GROQ_API_KEY=your_key

# Run
streamlit run app.py
```

## License

MIT License

## Author

**Vaibhav Goel**  
[GitHub](https://github.com/Vaibhav-804) • [LinkedIn](https://linkedin.com/in/vaibhav-goel-804)
