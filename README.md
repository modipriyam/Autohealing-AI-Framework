# AI-Powered Auto-Healing Playwright Framework (Python + Pytest + GPT-4o-mini)

This project demonstrates **AI-driven locator repair** using:
- Playwright (Python)
- Pytest
- OpenAI `gpt-4o-mini`
- DOM-based AI locator generation

## AI Healing Flow
When a locator fails:
1. Framework extracts the page’s DOM.
2. Sends DOM + expected purpose to OpenAI.
3. gpt-4o-mini returns the best new Playwright selector.
4. Selector is validated and persisted to `data/healed_locators.json`.

## Setup

### 1. Install dependencies
```
pip install -r requirements.txt
playwright install
```

### 2. Export your OpenAI API key
```
export OPENAI_API_KEY="your_key_here"
```

Windows:
```
setx OPENAI_API_KEY "your_key_here"
```

### 3. Run tests
```
pytest
```

## How to Customize
- Modify prompts in `ai/ai_locator_finder.py`
- Add pages & tests
- Extend DOM extraction logic
