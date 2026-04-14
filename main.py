from agent import MultiToolAgent

def main():
    print("╔══════════════════════════════════════╗")
    print("║     🤖 AgentX — Multi-Tool Agent     ║")
    print("║  Web Search | Calculator | Weather   ║")
    print("║         File Read/Write              ║")
    print("╚══════════════════════════════════════╝")
    print("\nType 'quit' to exit")

    agent = MultiToolAgent()

    demo_queries = [
        "What is the square root of 1764 multiplied by 3?",
        "Search for latest news about artificial intelligence agents",
        "What is the weather in Lahore right now?",
        "Write a file called 'ai_summary.txt' with a short summary about AI agents",
        "Read the file ai_summary.txt",
    ]

    print("\n🎯 Running Demo Queries...\n")
    for query in demo_queries:
        agent.run(query)
        print()

    print("\n" + "="*50)
    print("💬 Now enter your own queries:")
    print("="*50)

    while True:
        user_input = input("\nYou: ").strip()
        if user_input.lower() in ["quit", "exit", "q"]:
            print("👋 AgentX shutting down. Goodbye!")
            break
        if not user_input:
            continue
        agent.run(user_input)


if __name__ == "__main__":
    main()
    