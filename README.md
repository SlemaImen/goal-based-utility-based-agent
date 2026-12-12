# Enhance-Your-Escape: Goal-Based & Utility-Based Travel Agent

A multi-agent travel planning system built with [smolagents](https://github.com/huggingface/smolagents) that searches for flights and hotels, then evaluates them using **goal-based** and **utility-based** decision-making strategies.

## How It Works

The system runs in three steps:

1. **Manager Agent** — orchestrates a flight agent and a hotel agent to search for travel options via SerpAPI.
2. **Goal-Based Agent** — evaluates flight options against a budget constraint and assigns penalty scores to over-budget flights.
3. **Utility-Based Agent** — scores hotels by computing utility values from price and star rating, then combines them into a final ranking.

## Project Structure

```
├── main.py              # Entry point — runs all three steps
├── config.py            # Model and API key configuration
├── prompts.py           # System prompts for each agent
├── requirements.txt     # Python dependencies
├── agents/
│   ├── flight_agent.py  # Flight search agent
│   ├── hotel_agent.py   # Hotel search agent
│   ├── manager_agent.py # Orchestrator agent
│   ├── goal_agent.py    # Goal-based evaluation agent
│   └── utility_agent.py # Utility-based evaluation agent
└── tools/
    ├── flight_tool.py       # SerpAPI flight search tool
    ├── hotel_tool.py        # SerpAPI hotel search tool
    ├── goal_checker_tool.py # Budget goal checker tool
    └── utility_tools.py     # Price & rating utility tools
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/SlemaImen/goal-based-utility-based-agent.git
cd goal-based-utility-based-agent
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example file and fill in your API keys:

```bash
cp .env.example .env
```

Edit `.env` with your keys:

| Variable | Required | Description |
|---|---|---|
| `SERP_API_KEY` | Yes | [SerpAPI](https://serpapi.com/manage-api-key) key (250 free searches/month) |
| `OPENAI_API_KEY` | Yes | OpenAI API key (or compatible provider) |
| `OPENAI_API_BASE` | No | Custom base URL (defaults to `https://api.openai.com/v1`) |
| `MODEL_ID` | No | Model to use (defaults to `gpt-4o-mini`) |

### 4. Run

```bash
python main.py
```

## Example Output

The system will:
- Search for flights from Paris (CDG) to Frankfurt (FRA)
- Find 5-star hotels near Frankfurt Airport
- Evaluate flights against a $200 budget (goal-based)
- Rank hotels by price and star rating (utility-based)

## Technologies

- **[smolagents](https://github.com/huggingface/smolagents)** — Hugging Face lightweight agent framework
- **[SerpAPI](https://serpapi.com/)** — Google search API for flights and hotels
- **OpenAI GPT-4o-mini** — default LLM (configurable)
