import time
import sys

lyrics = [
"Agar tum saath ho...",
"Behti rehti...",
"Nahar nadiya si teri duniya mein...",
"Meri duniya hai teri chaahaton mein...",
"Main dhal jaati hoon teri aadaton mein...",
"Agar tum saath ho..."
]

for line in lyrics:
    for letter in line:
        print(letter, end="", flush=True)
        time.sleep(0.05)   # typing speed
    print()                # next line
    time.sleep(1)        # line delay