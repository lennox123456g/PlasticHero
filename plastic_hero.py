import os
import time
import random

def clear_screen():
    """Clear the terminal screen based on OS."""
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header():
    """Print the application header."""
    print("\033[32m" + "+" + "-" * 48 + "+\033[0m")
    print("\033[32m|\033[1m          PLASTIC TO LIFE HERO                    \033[0m\033[32m|\033[0m")
    print("\033[32m|\033[0m     Learn About Plastic Recycling                \033[32m|\033[0m")
    print("\033[32m" + "+" + "-" * 48 + "+\033[0m")
    print()

def print_menu():
    """Print the main menu options."""
    print("\033[32mSelect an option:\033[0m")
    print("\033[32m1. Learn About Plastic Types\033[0m")
    print("\033[32m2. Take the Recycling Challenge\033[0m")
    print("\033[32m3. Daily Challenge\033[0m")
    print("\033[32m4. Change Difficulty\033[0m")
    print("\033[32m5. View High Scores\033[0m")
    print("\033[32m6. Calculate Plastic Impact\033[0m")
    print("\033[32m7. View Ocean Impact\033[0m")
    print("\033[32m8. Play Memory Game\033[0m")
    print("\033[32m9. View Recycling Tips\033[0m")
    print("\033[32m10. Exit\033[0m")
    print()
    print("\033[32mType 'start' to begin or enter your choice (1-10)...\033[0m")

def plastic_types():
    """Display information about different plastic types."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mPLASTIC TYPES AND RECYCLABILITY\033[0m\n")
    
    plastics = [
        ("Type 1: PET (Polyethylene Terephthalate)", "Water bottles, soda bottles", "Highly recyclable"),
        ("Type 2: HDPE (High-Density Polyethylene)", "Milk jugs, detergent bottles", "Widely recyclable"),
        ("Type 3: PVC (Polyvinyl Chloride)", "Pipes, siding, flooring", "Limited recyclability"),
        ("Type 4: LDPE (Low-Density Polyethylene)", "Plastic bags, squeeze bottles", "Sometimes recyclable"),
        ("Type 5: PP (Polypropylene)", "Yogurt containers, bottle caps", "Increasingly recyclable"),
        ("Type 6: PS (Polystyrene)", "Foam cups, packaging", "Limited recyclability"),
        ("Type 7: Other/Mixed Plastics", "Various products", "Rarely recyclable")
    ]
    
    for plastic in plastics:
        print(f"\033[1m\033[32m{plastic[0]}\033[0m")
        print(f"Common items: {plastic[1]}")
        print(f"Recyclability: {plastic[2]}")
        print()
    
    input("\033[32mPress Enter to return to the main menu...\033[0m")

def recycling_challenge():
    """Interactive recycling challenge game."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mRECYCLING CHALLENGE\033[0m\n")
    
    items = [
        ("Plastic water bottle", "Recycling bin", 1),
        ("Greasy pizza box", "Trash bin", 2),
        ("Clean aluminum can", "Recycling bin", 1),
        ("Styrofoam container", "Trash bin", 2),
        ("Plastic grocery bag", "Special plastic film recycling", 3),
        ("Clean paper", "Recycling bin", 1),
        ("Used paper towel", "Compost or trash", 2),
        ("Glass jar", "Recycling bin", 1)
    ]
    
    random.shuffle(items)
    score = 0
    
    print("Sort the following items into the correct bin!\n")
    
    for i, item in enumerate(items[:5]):  # Show 5 random items
        print(f"Item {i+1}: {item[0]}")
        print("Where should this go?")
        print("1. Recycling bin")
        print("2. Trash bin")
        print("3. Special recycling")
        
        while True:
            try:
                choice = int(input("Enter your choice (1-3): "))
                if 1 <= choice <= 3:
                    break
                else:
                    print("Please enter a number between 1 and 3.")
            except ValueError:
                print("Please enter a valid number.")
        
        if choice == item[2]:
            print("\033[32mCorrect! ✓\033[0m")
            score += 1
        else:
            print(f"\033[31mIncorrect! The correct answer is: {item[1]} ✗\033[0m")
        
        print()
    
    print(f"Your score: {score}/5")
    if score == 5:
        print("\033[32mPerfect score! You're a recycling champion!\033[0m")
    elif score >= 3:
        print("\033[32mGood job! You're on your way to becoming a recycling expert.\033[0m")
    else:
        print("\033[33mKeep learning about recycling practices to improve your score!\033[0m")
    
    input("\nPress Enter to return to the main menu...")

def daily_challenge():
    """Display a daily recycling challenge."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mDAILY CHALLENGE\033[0m\n")
    
    challenges = [
        "Collect all plastic waste in your home today and sort it by type.",
        "Find one disposable plastic item you use and research a sustainable alternative.",
        "Wash and properly recycle at least 3 plastic containers today.",
        "Avoid using single-use plastics for the entire day.",
        "Take 5 minutes to learn about recycling programs in your local area.",
        "Create something useful from a plastic item you would normally throw away.",
        "Calculate your plastic footprint for the day using the calculator tool."
    ]
    
    # Use day of year to select a challenge (so it changes daily)
    day_of_year = time.localtime().tm_yday
    challenge_index = day_of_year % len(challenges)
    
    print("Today's challenge:")
    print(f"\033[33m{challenges[challenge_index]}\033[0m")
    print("\nComplete this challenge to reduce your plastic impact!")
    
    input("\nPress Enter to return to the main menu...")

def change_difficulty():
    """Change the application difficulty level."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mCHANGE DIFFICULTY\033[0m\n")
    
    print("Select difficulty level:")
    print("1. Beginner - Basic recycling concepts")
    print("2. Intermediate - More detailed information and challenges")
    print("3. Advanced - Expert recycling knowledge and difficult challenges")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            if 1 <= choice <= 3:
                break
            else:
                print("Please enter a number between 1 and 3.")
        except ValueError:
            print("Please enter a valid number.")
    
    difficulty_names = ["Beginner", "Intermediate", "Advanced"]
    print(f"\n\033[32mDifficulty changed to {difficulty_names[choice-1]}!\033[0m")
    print("The challenge complexity will adjust accordingly.")
    
    input("\nPress Enter to return to the main menu...")

def high_scores():
    """Display placeholder high scores."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mHIGH SCORES\033[0m\n")
    
    scores = [
        ("EcoWarrior", 950),
        ("PlasticFighter", 920),
        ("RecycleKing", 880),
        ("GreenHero", 850),
        ("EarthDefender", 820)
    ]
    
    print("Top Recycling Champions:")
    print("-" * 30)
    for i, (name, score) in enumerate(scores):
        print(f"{i+1}. {name}: {score} points")
    
    print("\nKeep playing to get your name on the leaderboard!")
    
    input("\nPress Enter to return to the main menu...")

def calculate_impact():
    """Calculate plastic impact based on user input."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mCALCULATE YOUR PLASTIC IMPACT\033[0m\n")
    
    try:
        bottles = int(input("How many plastic bottles do you use per week? "))
        bags = int(input("How many plastic bags do you use per week? "))
        containers = int(input("How many plastic food containers do you use per week? "))
        
        annual_bottles = bottles * 52
        annual_bags = bags * 52
        annual_containers = containers * 52
        
        total_items = annual_bottles + annual_bags + annual_containers
        
        # Simple estimates (for demonstration)
        weight_kg = total_items * 0.02  # Assuming average 20g per item
        co2_kg = weight_kg * 6  # Approximate CO2 footprint
        
        print("\n\033[32mYour Annual Plastic Footprint:\033[0m")
        print(f"Total plastic items: {total_items}")
        print(f"Estimated weight: {weight_kg:.1f} kg")
        print(f"Estimated CO2 equivalent: {co2_kg:.1f} kg")
        
        if total_items < 100:
            print("\n\033[32mYour plastic usage is low! Great job!\033[0m")
        elif total_items < 300:
            print("\n\033[33mYour plastic usage is moderate. There's room for improvement.\033[0m")
        else:
            print("\n\033[31mYour plastic usage is high. Consider reducing single-use plastics.\033[0m")
        
        print("\nTip: Reducing your plastic use by just 10% could save significant resources!")
    
    except ValueError:
        print("\n\033[31mPlease enter valid numbers for the calculation.\033[0m")
    
    input("\nPress Enter to return to the main menu...")

def ocean_impact():
    """Display information about ocean plastic pollution."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mOCEAN PLASTIC IMPACT\033[0m\n")
    
    facts = [
        "Approximately 8 million metric tons of plastic enter our oceans every year.",
        "By 2050, there could be more plastic than fish in the ocean by weight.",
        "Plastic has been found in the deepest part of the ocean, the Mariana Trench.",
        "Over 700 marine species are threatened by plastic pollution.",
        "A plastic bottle can take 450+ years to break down in the ocean."
    ]
    
    for fact in facts:
        print(f"• {fact}")
    
    print("\n\033[32mWhat You Can Do:\033[0m")
    print("1. Reduce single-use plastics in your daily life")
    print("2. Participate in beach or waterway cleanups")
    print("3. Support organizations working to combat ocean plastic pollution")
    print("4. Choose products with less packaging or recyclable packaging")
    
    input("\nPress Enter to return to the main menu...")

def memory_game():
    """Simple memory game about recycling symbols."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mRECYCLING MEMORY GAME\033[0m\n")
    
    print("Match the recycling symbols with their meanings!\n")
    
    symbols = [
        ("♻️", "Universal Recycling Symbol"),
        ("1", "PET - Polyethylene Terephthalate"),
        ("2", "HDPE - High-Density Polyethylene"),
        ("3", "PVC - Polyvinyl Chloride"),
        ("4", "LDPE - Low-Density Polyethylene"),
        ("5", "PP - Polypropylene"),
        ("6", "PS - Polystyrene"),
        ("7", "Other/Mixed Plastics")
    ]
    
    # Create a simplified version of the game for console play
    random.shuffle(symbols)
    score = 0
    
    for i in range(0, min(6, len(symbols)), 2):
        # Show a pair of symbols and their positions
        options = [symbols[i], symbols[i+1]]
        random.shuffle(options)
        
        print(f"Symbol A: {options[0][0]}   Symbol B: {options[1][0]}")
        print("\nMeanings:")
        print(f"1. {options[0][1]}")
        print(f"2. {options[1][1]}")
        
        try:
            print("\nMatch symbols to meanings:")
            match_a = int(input("Symbol A matches with (1 or 2): "))
            match_b = int(input("Symbol B matches with (1 or 2): "))
            
            correct_a = match_a == 1 and match_b == 2
            correct_b = match_a == 2 and match_b == 1
            
            if correct_a or correct_b:
                print("\n\033[32mCorrect match! ✓\033[0m")
                score += 1
            else:
                print("\n\033[31mIncorrect match. ✗\033[0m")
                print(f"Symbol A ({options[0][0]}) is {options[0][1]}")
                print(f"Symbol B ({options[1][0]}) is {options[1][1]}")
        
        except ValueError:
            print("\n\033[31mInvalid input. Skipping this round.\033[0m")
        
        print("\n" + "-" * 40 + "\n")
    
    print(f"Your final score: {score}/3")
    
    if score == 3:
        print("\033[32mPerfect score! You're a recycling symbol expert!\033[0m")
    elif score >= 1:
        print("\033[33mGood effort! Keep learning those recycling symbols.\033[0m")
    else:
        print("\033[31mKeep practicing to improve your knowledge of recycling symbols.\033[0m")
    
    input("\nPress Enter to return to the main menu...")

def recycling_tips():
    """Display practical recycling tips."""
    clear_screen()
    print_header()
    print("\033[1m\033[32mRECYCLING TIPS\033[0m\n")
    
    tips = [
        ("Clean before recycling", "Rinse containers to remove food residue."),
        ("Remove labels", "When possible, remove paper labels from plastic containers."),
        ("Caps and lids", "Check local guidelines about recycling caps and lids."),
        ("Don't bag recyclables", "Place items loose in your recycling bin."),
        ("No small items", "Items smaller than a credit card generally can't be recycled."),
        ("Flatten cardboard", "Break down boxes to save space."),
        ("Know your numbers", "Check the recycling symbol (1-7) and local acceptance."),
        ("Avoid wishcycling", "Don't recycle items you're unsure about; check first.")
    ]
    
    for title, description in tips:
        print(f"\033[32m{title}:\033[0m")
        print(f"  {description}")
        print()
    
    input("Press Enter to return to the main menu...")

def exit_program():
    """Exit the application with a farewell message."""
    clear_screen()
    print_header()
    print("\033[32mThank you for using PLASTIC TO LIFE HERO!\033[0m")
    print("\nRemember: Every small action to reduce plastic waste makes a difference.")
    print("Keep recycling and sharing what you've learned with others.")
    print("\nGoodbye!")
    time.sleep(2)
    clear_screen()
    exit()

def main():
    """Main application loop."""
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("> ").strip().lower()
        
        if choice == 'start' or choice == '1':
            plastic_types()
        elif choice == '2':
            recycling_challenge()
        elif choice == '3':
            daily_challenge()
        elif choice == '4':
            change_difficulty()
        elif choice == '5':
            high_scores()
        elif choice == '6':
            calculate_impact()
        elif choice == '7':
            ocean_impact()
        elif choice == '8':
            memory_game()
        elif choice == '9':
            recycling_tips()
        elif choice == '10' or choice == 'exit':
            exit_program()
        else:
            print("\033[31mInvalid choice. Please try again.\033[0m")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted. Exiting...")
        time.sleep(1)
        clear_screen()
        exit()