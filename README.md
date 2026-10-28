# Cross-Domain Solution Matcher

An LLM-based system built with DSPy that takes a problem description in one domain and searches for analogous solutions in completely different fields.

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY='your-key-here'   # or put it in a .env file
python example_usage.py                     # menu of example problems
```

## Overview

The Cross-Domain Solution Matcher helps you discover innovative solutions by finding analogies in unexpected domains. For example:

- **"How do I reduce customer churn?"** → Finds strategies from biological immune systems, ecosystem resilience patterns, relationship psychology, etc.
- **"How can I improve team collaboration?"** → Discovers insights from ant colonies, jazz improvisation, cellular networks, etc.

## How It Works

The system uses a multi-stage DSPy pipeline:

1. **Problem Analysis**: Extracts core characteristics and abstracts the challenge
2. **Domain Mapping**: Identifies 5-7 completely different domains with analogous challenges
3. **Solution Extraction**: Pulls specific strategies from each domain
4. **Synthesis**: Combines insights into actionable recommendations

## Architecture

See [ARCHITECTURE.md](ARCHITECTURE.md) for the full pipeline diagram and data flow.

### DSPy Modules

- **`ProblemAnalyzer`**: Uses `ChainOfThought` to analyze problems and extract core characteristics
- **`DomainMapper`**: Identifies analogous domains using reasoning
- **`SolutionExtractor`**: Extracts domain-specific solutions
- **`SolutionSynthesizer`**: Combines solutions into coherent recommendations
- **`CrossDomainSolutionMatcher`**: Main pipeline orchestrating all modules

### Key Features

- Structured output using Pydantic models
- Chain-of-thought reasoning for better results
- Configurable number of domains to explore
- Formatted output for readability

## Installation

1. Clone this repository or download the files

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your Anthropic API key (environment variable or a `.env` file, loaded with python-dotenv):
```bash
export ANTHROPIC_API_KEY='your-key-here'
```

## Usage

### Basic Usage

```python
import dspy
from cross_domain_matcher import CrossDomainSolutionMatcher, format_results

# Configure Claude Sonnet 4.5
lm = dspy.LM('anthropic/claude-sonnet-4-5-20250929', max_tokens=45000)
dspy.configure(lm=lm)

# Create the matcher with verbose mode (shows thinking process)
matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)

# Analyze a problem
problem = "How do I reduce customer churn in my SaaS business?"
result = matcher(problem_description=problem)

# Print formatted results
print(format_results(result))
```

### Verbose Mode - "Ultrathink" 🧠

By default, the system shows its thinking process in real-time with **rich markdown formatting**:

```python
# Verbose mode (default) - see the thinking process with rich formatting
matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)

# Silent mode - only see final results
matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=False)
```

**What you'll see in verbose mode:**
- 🔍 **Stage 1:** Problem analysis with core challenge extraction (in color-coded panels)
- 🌍 **Stage 2:** Analogous domain mapping with reasoning (markdown formatted)
- ⚡ **Stage 3:** Solution extraction from each domain (with progress counter)
- 🎯 **Stage 4:** Synthesis of patterns and recommendations (in styled boxes)

**Features:**
- ✨ **Rich terminal formatting** with colors and styled panels
- 📝 **Markdown rendering** for bullet points, bold text, and headers
- 📊 **Structured panels** showing intermediate results
- 🎨 **Color-coded stages** for easy visual tracking

Try it:
```bash
python cross_domain_matcher.py
```

### Interactive Examples

Run the example script to try different scenarios:

```bash
python example_usage.py
```

This provides a menu with pre-built examples:
1. Customer Churn (SaaS)
2. Remote Team Collaboration
3. Supply Chain Resilience
4. Student Learning Retention
5. Innovation Culture
6. Custom Problem (Interactive)

### Accessing Specific Results

```python
# Get the core challenge
print(result.core_challenge)

# Get explored domains
print(result.explored_domains)

# Get top recommendation
print(result.recommendations[0])

# Get detailed solutions
for solution in result.detailed_solutions:
    print(f"Domain: {solution['domain']}")
    print(f"Solution: {solution['solution']}")
    print(f"Implementation: {solution['implementation_ideas']}")
```

## Output Formatting

### Rich Markdown in Terminal

All output uses the `rich` library for beautiful terminal formatting:

```python
# Format results with rich markdown (default)
format_results(result, use_rich=True)

# Plain text output (for piping or logging)
format_results(result, use_rich=False)
```

**Rich formatting features:**
- Color-coded panels with borders
- Markdown rendering (bold, bullets, headers)
- Structured sections with visual hierarchy
- Emoji and unicode symbols

See [ULTRATHINK.md](ULTRATHINK.md) for detailed documentation.

## Configuration

### Language Model

The system is configured to use **Claude Sonnet 4.5** (`claude-sonnet-4-5-20250929`), which is the latest and most capable model from Anthropic.

```python
lm = dspy.LM('anthropic/claude-sonnet-4-5-20250929', max_tokens=45000)
dspy.configure(lm=lm)
```

**Why Claude Sonnet 4.5?**
- Superior reasoning capabilities for complex analogical thinking
- Better at identifying non-obvious cross-domain connections
- Higher quality synthesis of multiple solution strategies
- More creative and nuanced domain mapping
- 45k max tokens allows for comprehensive, detailed analysis

You can change to other models if needed:
```python
# Other Anthropic models
lm = dspy.LM('anthropic/claude-3-opus-20240229', max_tokens=4000)

# OpenAI models
lm = dspy.LM('openai/gpt-4', max_tokens=4000)

# Local models
lm = dspy.LM('ollama/llama3', api_base='http://localhost:11434', max_tokens=4000)
```

### Parameters

- **`max_domains`**: Number of domains to explore (default: 5)
  ```python
  matcher = CrossDomainSolutionMatcher(max_domains=7)
  ```

## Example Output

```
================================================================================
CROSS-DOMAIN SOLUTION MATCHER RESULTS
================================================================================

ORIGINAL PROBLEM:
  How do I reduce customer churn in my SaaS business?

CORE CHALLENGE (Abstracted):
  Maintaining sustained engagement and preventing attrition in a system
  where participants can freely leave

KEY CHARACTERISTICS:
  • Voluntary participation
  • Early-stage vulnerability
  • Competing alternatives
  • Value must be continuously demonstrated

EXPLORED DOMAINS:
  • Biological Immune Systems
  • Ecosystem Resilience
  • Social Network Dynamics
  • Addiction Psychology
  • Jazz Improvisation

--------------------------------------------------------------------------------
CROSS-DOMAIN SOLUTIONS
--------------------------------------------------------------------------------

1. BIOLOGICAL IMMUNE SYSTEMS
   Solution: Immune systems maintain health through constant monitoring,
   rapid response to threats, and memory of past challenges...

   Implementation Ideas:
     • Create an "early warning system" that detects disengagement signals
     • Build "immune memory" by learning from past churn patterns
     • Develop rapid response protocols for at-risk customers
     ...
```

## Project Structure

```
Cross-Domain-Solution-Matcher/
├── cross_domain_matcher.py   # Main module with DSPy implementation
├── example_usage.py           # Interactive examples
├── ARCHITECTURE.md            # Pipeline diagram and data flow
├── requirements.txt           # Dependencies
└── README.md                  # This file
```

## How to Extend

### Add Custom Signatures

```python
class YourCustomSignature(dspy.Signature):
    """Your description here"""
    input_field: str = dspy.InputField(desc="Description")
    output_field: str = dspy.OutputField(desc="Description")
```

### Create Custom Modules

```python
class YourModule(dspy.Module):
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(YourCustomSignature)

    def forward(self, input_field):
        return self.predictor(input_field=input_field)
```

### Optimize with DSPy

You can optimize the modules using DSPy's optimization features:

```python
from dspy.teleprompt import BootstrapFewShot

# Define a metric
def quality_metric(example, prediction, trace=None):
    # Your evaluation logic
    return score

# Optimize
optimizer = BootstrapFewShot(metric=quality_metric)
optimized_matcher = optimizer.compile(matcher, trainset=examples)
```

## Use Cases

- **Business Strategy**: Find unconventional approaches to business challenges
- **Product Development**: Discover design patterns from other domains
- **Education**: Develop new teaching methodologies
- **Research**: Generate novel research hypotheses
- **Problem-Solving**: Break through mental blocks with fresh perspectives

## Tips for Best Results

1. **Be Specific**: Provide detailed problem descriptions with context
2. **Experiment with Models**: Different LLMs may find different analogies
3. **Adjust Domain Count**: More domains = more ideas, but takes longer
4. **Iterate**: Use insights to refine your problem statement

## Limitations

- Quality depends on the underlying LLM's knowledge
- May require multiple runs to find the best analogies
- Some mappings may require creative interpretation
- Cost scales with number of domains explored

## Contributing

Contributions welcome! Areas for improvement:
- Add more domain-specific extractors
- Implement caching for common problems
- Add evaluation metrics
- Create a web interface
- Add optimization examples

## References

- [DSPy Documentation](https://dspy-docs.vercel.app/)
- [DSPy GitHub](https://github.com/stanfordnlp/dspy)

## License

MIT License - feel free to use and modify
