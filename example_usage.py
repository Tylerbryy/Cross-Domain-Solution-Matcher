"""
Example Usage of Cross-Domain Solution Matcher
==============================================

This script demonstrates various use cases for the Cross-Domain Solution Matcher.
"""

import os
from dotenv import load_dotenv
import dspy
from cross_domain_matcher import CrossDomainSolutionMatcher, format_results

# Load environment variables from .env file
load_dotenv()


def setup_language_model():
    """
    Configure Claude Sonnet 4.5 as the language model.
    """

    # Using Claude Sonnet 4.5 - latest and most capable
    lm = dspy.LM('anthropic/claude-sonnet-4-5-20250929', max_tokens=45000)
    dspy.configure(lm=lm)

    print("Language model configured: Claude Sonnet 4.5 (claude-sonnet-4-5-20250929)")
    print("Make sure ANTHROPIC_API_KEY is set in your environment.\n")


def example_customer_churn():
    """Example: Reducing customer churn in a SaaS business"""

    print("\n" + "=" * 80)
    print("EXAMPLE 1: Customer Churn Problem")
    print("=" * 80 + "\n")

    problem = """
    How do I reduce customer churn in my SaaS business? We're seeing 8% monthly churn,
    especially among users who don't engage with our product in the first 30 days.
    We've tried email campaigns but they're not very effective.
    """

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def example_team_collaboration():
    """Example: Improving team collaboration in a remote setting"""

    print("\n" + "=" * 80)
    print("EXAMPLE 2: Remote Team Collaboration")
    print("=" * 80 + "\n")

    problem = """
    Our remote engineering team is struggling with collaboration. People work in silos,
    information gets lost, and we have too many meetings but still miss important context.
    How can we improve coordination without adding more overhead?
    """

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def example_supply_chain():
    """Example: Supply chain resilience"""

    print("\n" + "=" * 80)
    print("EXAMPLE 3: Supply Chain Resilience")
    print("=" * 80 + "\n")

    problem = """
    Our manufacturing company depends on a complex global supply chain. Recent disruptions
    have caused delays and cost overruns. We need strategies to make our supply chain more
    resilient without significantly increasing costs.
    """

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def example_learning_retention():
    """Example: Improving student learning retention"""

    print("\n" + "=" * 80)
    print("EXAMPLE 4: Student Learning Retention")
    print("=" * 80 + "\n")

    problem = """
    Students in our online courses complete the material but forget most of it within weeks.
    We need strategies to improve long-term retention and help students actually apply
    what they've learned in real situations.
    """

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def example_innovation_culture():
    """Example: Building an innovation culture"""

    print("\n" + "=" * 80)
    print("EXAMPLE 5: Innovation Culture")
    print("=" * 80 + "\n")

    problem = """
    Our company has become risk-averse and innovation has stalled. Employees are afraid
    to propose new ideas or experiment because past failures were punished. How can we
    rebuild a culture that encourages experimentation and innovation?
    """

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def custom_problem_interactive():
    """Interactive mode: Enter your own problem"""

    print("\n" + "=" * 80)
    print("INTERACTIVE MODE: Enter Your Problem")
    print("=" * 80 + "\n")

    print("Describe your problem (press Enter twice when done):")
    lines = []
    while True:
        line = input()
        if line == "":
            if lines and lines[-1] == "":
                break
            lines.append(line)
        else:
            lines.append(line)

    problem = "\n".join(lines).strip()

    if not problem:
        print("No problem entered. Exiting.")
        return

    print("\nAnalyzing your problem...\n")

    matcher = CrossDomainSolutionMatcher(max_domains=5, verbose=True)
    result = matcher(problem_description=problem)

    print(format_results(result))


def main():
    """
    Main entry point with menu for different examples.
    """

    print("=" * 80)
    print("Cross-Domain Solution Matcher - Examples")
    print("=" * 80)

    # Setup language model
    try:
        setup_language_model()
    except Exception as e:
        print(f"\nError configuring language model: {e}")
        print("\nMake sure ANTHROPIC_API_KEY is set in your environment:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        return

    # Menu
    while True:
        print("\nSelect an example to run:")
        print("  1. Customer Churn (SaaS)")
        print("  2. Remote Team Collaboration")
        print("  3. Supply Chain Resilience")
        print("  4. Student Learning Retention")
        print("  5. Innovation Culture")
        print("  6. Custom Problem (Interactive)")
        print("  0. Exit")
        print()

        choice = input("Enter your choice (0-6): ").strip()

        if choice == "1":
            example_customer_churn()
        elif choice == "2":
            example_team_collaboration()
        elif choice == "3":
            example_supply_chain()
        elif choice == "4":
            example_learning_retention()
        elif choice == "5":
            example_innovation_culture()
        elif choice == "6":
            custom_problem_interactive()
        elif choice == "0":
            print("\nExiting. Thank you!")
            break
        else:
            print("\nInvalid choice. Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()