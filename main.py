import os

ENTRY = "Auto-reply: I'm out of office chasing a red dot that owes me money; I'll respond after my nap, snacks, and a formal apology from the vacuum."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(ENTRY)

if __name__ == '__main__':
    main()
