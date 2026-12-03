import random

def play():
    guess = input("Predict heads or tails: ").strip().lower()
    if guess not in ("heads", "tails"):
        print("Please enter heads or tails."); return
    toss = random.choice(("heads", "tails"))
    result = "win" if guess == toss else "lose"
    print("guess =", guess)
    print("toss =", toss)
    print("result =", result)
    print("Correct prediction:", result == "win")

if __name__ == "__main__":
    # Run with: python -m pdb 63_debugging_coin_toss_game.py
    breakpoint()  # Inspect using: p guess, p toss, n, c after variables are assigned.
    play()
