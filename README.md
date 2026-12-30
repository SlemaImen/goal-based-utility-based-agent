# Enhance-Your-Escape: Goal-Based & Utility-Based Travel Agent

A multi-agent travel planning system built with [smolagents](https://github.com/huggingface/smolagents). It searches for flights, hotels, activities and restaurants, then evaluates them using **goal-based** and **utility-based** decision-making strategies.

## How It Works

The system runs in three steps:

1. **Manager Agent**: coordinates four specialized agents (flights, hotels, activities, restaurants) that search for travel options via SerpAPI.
2. **Goal-Based Agent**: checks each option against the budget of its category, then checks the cheapest selection against the total trip budget. If a price is missing, the agent is instructed to report the total as "cannot be verified".
3. **Utility-Based Agent**: scores and ranks the options in each category using several criteria.

| Category | Budget | Utility criteria |
|---|---|---|
| Flights | 200 EUR | Price, duration, number of stops |
| Hotels | 300 EUR (total stay) | Price, star rating |
| Activities | 100 EUR | Price, duration |
| Restaurants | 100 EUR | Price, customer rating |
| **Total trip** | **700 EUR** | |

## Project Structure

```
├── main.py                    # Entry point, runs all three steps
├── config.py                  # Model configuration and API key validation
├── core.py                    # Uses the private core when it is installed
├── prompts.py                 # System prompts of the agents (demo version)
├── utils.py                   # Agent response validation
├── requirements.txt           # Python dependencies
├── agents/
│   ├── flight_agent.py        # Flight search agent
│   ├── hotel_agent.py         # Hotel search agent
│   ├── activity_agent.py      # Activity search agent
│   ├── restaurant_agent.py    # Restaurant search agent
│   ├── manager_agent.py       # Orchestrator agent
│   ├── goal_agent.py          # Goal-based evaluation agent
│   └── utility_agent.py       # Utility-based evaluation agent
└── tools/
    ├── flight_tool.py         # Google Flights search (one-way and round trip)
    ├── hotel_tool.py          # Google Hotels search
    ├── activities_tool.py     # Google Maps activity search
    ├── restaurants_tool.py    # Google Maps restaurant search
    ├── goal_checker_tool.py   # Budget check for a single option
    ├── total_budget_checker.py # Budget check for the whole trip
    └── utility_tools.py       # Price, rating, duration, stops and combined scores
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

If an API key is missing from `.env`, the program stops and names the missing key.

## Example Scenario

The default scenario in `main.py` plans a 2-day trip from Paris (CDG) to Frankfurt (FRA), departing 30 days from today. The system will:

- Search for 2 flight options
- Find 5-star hotels within 15 km of Frankfurt Airport
- Find activities and restaurants in Frankfurt
- Check each category and the whole trip against the budgets above
- Rank the options in each category by utility score

To change the trip, edit the task in `run_travel_search()`. To change the budgets, edit the values in `run_goal_evaluation()`.

## Demo Core and Private Core

This repository contains a simple demo version of the prompts and of the goal and utility scores. The full version is in a private package, `travel_core`. The program runs with either one: when the package is installed, `core.py` uses it in place of the demo modules. Set `TRAVEL_CORE=demo` to keep the demo version.

## Known Limitations

The activity and restaurant tools do not return prices, so the total budget often cannot be fully verified.

## Technologies

- **[smolagents](https://github.com/huggingface/smolagents)** — Hugging Face lightweight agent framework
- **[SerpAPI](https://serpapi.com/)** — Google search API for flights, hotels, activities and restaurants
- **OpenAI GPT-4o-mini** — default LLM (configurable)
