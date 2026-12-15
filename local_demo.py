from research_agent import conduct_research
from datetime import datetime
import os

print("=" * 55)
print("       AI RESEARCH ASSISTANT")
print("=" * 55)
print("Enter a research topic to generate a report.")
print("Type 'exit' to close the application.")

while True:
    topic = input("\nEnter Research Topic: ").strip()

    if topic.lower() in ["exit", "quit", "exxit"]:
        print("Thank you for using AI Research Assistant!")
        break

    if not topic:
        print("Please enter a valid topic.")
        continue

    print("\nResearching... Please wait.\n")

    result = conduct_research(topic)

    print("=" * 55)
    print("              RESEARCH REPORT")
    print("=" * 55)
    print(result)

    if result.startswith("Research error:"):
        print("\nReport could not be generated.")
        continue

    os.makedirs("research_reports", exist_ok=True)

    filename = datetime.now().strftime("research_%Y%m%d_%H%M%S.txt")
    filepath = os.path.join("research_reports", filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write("AI RESEARCH ASSISTANT\n")
        file.write(f"Research Topic: {topic}\n\n")
        file.write(result)

    print(f"\nReport saved successfully: {filepath}")
    print("\n" + "=" * 55)