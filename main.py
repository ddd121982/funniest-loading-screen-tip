import os

# Funniest Loading Screen Tip for Real Life Wins: a single loading-screen
# tip, second person, one clean turn. The chore is the laundry that never
# ends; the turn is treating the pile like a video-game enemy that only
# looks undefeated because you keep letting it respawn.
TIP = "Tip: fold one shirt now — the laundry pile only looks undefeated because you keep letting it respawn."

def main():
    # The gate requires 1 to 160 characters, not only whitespace.
    text = TIP.strip()
    assert 1 <= len(text) <= 160, f"tip must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"tip must be at most 25 words, got {len(text.split())}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
