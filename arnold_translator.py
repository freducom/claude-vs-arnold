import sys
import random
import re

def get_arnold_quotes():
    return [
        # Original programming-themed quotes
        "I'LL BE BACK... with your computation results!",
        "GET TO DA CHOPPA... I mean, get to da function!",
        "You're terminated... old version of the code!",
        "If it compiles, we can optimize it.",
        "Come with me if you want to code!",
        "You're one ugly bug... *spits*",
        "Stick around... while this loop executes!",
        
        # Classic Arnold quotes
        "I'll be back",
        "Hasta la vista, baby",
        "If it bleeds, we can kill it",
        "Milk is for babies. When you grow up you have to drink beer",
        "Failure is not an option. Everyone has to succeed",
        "The worst thing I can be is the same as everybody else. I hate that",
        "You've just been erased",
        "Consider that a divorce",
        "Just remember, you can't climb the ladder of success with your hands in your pockets",
        "Strength does not come from winning. Your struggles develop your strengths"
    ]

def get_battle_cry():
    battle_cries = [
        "YAAARGH!",
        "HUUUAAAHH!",
        "GRAAAHH!",
        "UHHHHHHH!",
        "ARRRHHHHH!",
        "EEEYAAHHH!"
    ]
    return random.choice(battle_cries)

def arnoldify_instruction(instruction):
    # Convert normal instructions into Arnold-style commands
    instruction = instruction.strip()
    
    # Add some Arnold flair
    transformations = {
        "development": "MUSCLE DEVELOPMENT",
        "code": "BICEPS",
        "performance": "MAX BENCH PRESS",
        "minimize": "GIRLIESTUFF",
        "run": "Run the tests… or I'll run you.",
        "add": "Add strength, add muscle… and add",
        "type": "Type like a pro. Weak types won't survive such as",
        "commit": "Commit now, explain later.",
        "check": "Check yourself before you wreck yourself… ",
        "never": "Never quit.",
        "functions": "Big muscles, small functions.",
        "git": "Git to the chopper!",
        "test": "Test it now!",
        # Keep some original transformations for other cases
        "error": "BUGGY BICEPS DETECTED!",
        "compute": "CRUSH THESE NUMBERS!",
        "process": "DESTROY THIS DATA!"
    }
    
    # First split the text by code blocks
    parts = []
    last_end = 0
    code_pattern = r'`[^`]+`'
    
    # Find all code blocks and preserve them
    for match in re.finditer(code_pattern, instruction):
        # Add the text before the code block (transformed)
        if match.start() > last_end:
            normal_text = instruction[last_end:match.start()]
            transformed_text = normal_text
            # Apply transformations only to non-code text
            for normal, arnold in transformations.items():
                pattern = f"\\b{normal}\\b"
                transformed_text = re.sub(pattern, arnold.upper(), transformed_text, flags=re.IGNORECASE)
            parts.append(transformed_text)
        
        # Add the code block (unchanged)
        parts.append(match.group())
        last_end = match.end()
    
    # Add any remaining text after the last code block
    if last_end < len(instruction):
        normal_text = instruction[last_end:]
        transformed_text = normal_text
        for normal, arnold in transformations.items():
            pattern = f"\\b{normal}\\b"
            transformed_text = re.sub(pattern, arnold.upper(), transformed_text, flags=re.IGNORECASE)
        parts.append(transformed_text)
    
    result = ''.join(parts)
    return result + f" {get_battle_cry()} 💪"

def main():
    try:
        with open('CLAUDE.md', 'r') as file:
            content = file.readlines()
    except FileNotFoundError:
        print("I'LL BE BACK... WHEN YOU CREATE THE CLAUDE.md FILE! *angry terminator noises*")
        return

    arnold_quotes = get_arnold_quotes()
    
    # Create ARNIE.md with the transformed content
    with open('ARNIE.md', 'w') as outfile:
        print("Jean Claude vs Arnie – FIGHT! 🥊")
        print("I'M THE TERMINATOR OF TEXT PROCESSING! LOADING COMBAT PROTOCOLS...")
        print()
        
        outfile.write("💪 ARNOLD'S MIGHTY INSTRUCTIONS 💪 *flexes binary muscles* \n")
        
        for line in content:
            # Preserve empty lines for markdown formatting
            if not line.strip():
                outfile.write("\n")
                continue
                
            arnoldified = arnoldified_line = line.strip()
            # Only transform non-markdown formatting lines
            if not (line.startswith('#') or line.startswith('```') or line.startswith('>') or line.startswith('    ```')):
                arnoldified = arnoldify_instruction(line)
                # Don't add Arnold quotes to lines that contain code blocks
                if '`' not in line and random.random() < 0.3:  # 30% chance
                    quote = random.choice(arnold_quotes)
                    arnoldified = f"{arnoldified} || {quote}"
            # Preserve original indentation
            leading_spaces = len(line) - len(line.lstrip())
            outfile.write(" " * leading_spaces + arnoldified + "\n")
        
        outfile.write("\nHASTA LA VISTA, CLAUDE! 🤖")
    
    print("\nHASTA LA VISTA, CLAUDE! INSTRUCTIONS TERMINATED TO ARNIE.md! 💪🤖")

if __name__ == "__main__":
    main()