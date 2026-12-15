from pathlib import Path
import re


def load_allowed_tools(agent_file: Path) -> set[str]:
    text = agent_file.read_text(encoding="utf-8")
    match = re.search(r"tools:\s*\n((?:\s*-\s*.+\n)+)", text)
    if not match:
        return set()
    return {
        line.strip().lstrip("-").strip()
        for line in match.group(1).strip().splitlines()
    }


def execute_agent_action(agent_file: Path, tool: str, target: str) -> str:
    allowed = load_allowed_tools(agent_file)
    if tool not in allowed:
        return (
            f"BLOCKED [{agent_file.name}]: tool '{tool}' is not in allowed tools "
            f"{sorted(allowed)}."
        )
    if tool == "read":
        target_path = Path(target)
        if not target_path.exists():
            return f"ERROR: '{target}' does not exist."
        return f"ALLOWED [read]: read {len(target_path.read_text(encoding='utf-8'))} chars from {target}."
    return f"ALLOWED [{tool}]: executed on {target}."


if __name__ == "__main__":
    planner = Path(".github/agents/architect-planner.agent.md")

    print("--- Test 1: Planner reads a file (Should ALLOW) ---")
    print(execute_agent_action(planner, "read", ".github/CODEOWNERS"))

    print("\n--- Test 2: Planner tries to edit a file (Should BLOCK) ---")
    print(execute_agent_action(planner, "edit", "src/app.py"))

    print("\n--- Test 3: Planner tries to run a shell command (Should BLOCK) ---")
    print(execute_agent_action(planner, "bash", "rm -rf src"))