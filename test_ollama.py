
from agents.requirements_agent import RequirementsAnalysisAgent


def main():

    # Create agent
    agent = RequirementsAnalysisAgent()

    # Sample business requirement
    requirement = """
    The system should allow users to log in
    quickly and securely.
    """

    # Analyse requirement
    result = agent.analyze_requirement(requirement)

    # Display structured output
    print("\nREQUIREMENTS ANALYSIS REPORT")
    print("=" * 40)

    print(result.model_dump_json(indent=2))


if __name__ == "__main__":
    main()

