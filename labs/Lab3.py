try:
    from helpers import inputs
except:
    inputs = None
from colorama import Fore, Style, init as colorama_init


class Person:
    def __init__(self, name, interest):
        self.name = name
        self.interest = interest
    
    def __str__(self):
        return f"{self.name}: {', '.join(self.interest)}"

def run():
    people = [
    Person("Alice", ["coding", "gaming", "music", "reading"]),
    Person("Bob", ["gaming", "sports", "music", "cooking"]),
    Person("Charlie", ["coding", "reading", "music", "hiking"]),
    Person("Diana", ["painting", "music", "cooking", "reading"]),
    Person("Eve", ["gaming", "coding", "sports", "music"]),
    Person("Frank", ["hiking", "cooking", "reading", "sports"]),
    Person("Grace", ["coding", "painting", "music", "gaming"]),
    Person("Henry", ["reading", "hiking", "sports", "cooking"]),
    Person("Iris", ["music", "gaming", "painting", "reading"]),
    Person("Jack", ["coding", "sports", "anime figure collecting", "music"]),
   ]
    colorama_init(autoreset=True)
    
 
    inputs.clear_console()
    print(f"{Fore.CYAN}{Style.BRIGHT}=== INTEREST MATCHER ==={Style.RESET_ALL}\n")
    
   
    print(f"{Fore.MAGENTA}Select a person to find matches:{Style.RESET_ALL}\n")
    for i, person in enumerate(people, 1):
        print(f"{Fore.YELLOW}{i}. {person.name}{Style.RESET_ALL}")
    
   
    choice = inputs.get_int_in_range(f"\n{Fore.CYAN}Enter person number: {Style.RESET_ALL}", 1, len(people))
    selected_person = people[choice - 1]
    
    print(f"\n{Fore.GREEN}Selected: {selected_person.name}{Style.RESET_ALL}")
    print(f"{Fore.WHITE}Interests: {', '.join(selected_person.interest)}{Style.RESET_ALL}\n")
    
  
    matches = []
    for person in people:
        if person != selected_person:
            # Find shared interests
            shared = set(selected_person.interest) & set(person.interest)
            shared_count = len(shared)
            matches.append({
                'person': person,
                'shared_interests': shared,
                'shared_count': shared_count
            })
    
   
    matches.sort(key=lambda x: x['shared_count'], reverse=True)
    
  
    print(f"{Fore.CYAN}{Style.BRIGHT}--- MATCH RESULTS ---{Style.RESET_ALL}\n")
    
    for i, match in enumerate(matches, 1):
        shared_count = match['shared_count']
        person = match['person']
        shared_interests = match['shared_interests']
        
        # Color code based on match strength
        if shared_count >= 3:
            color = Fore.GREEN
            emoji = "🔥"
        elif shared_count == 2:
            color = Fore.YELLOW
            emoji = "✨"
        elif shared_count == 1:
            color = Fore.BLUE
            emoji = "💫"
        else:
            color = Fore.WHITE
            emoji = "❌"
        
        print(f"{color}{emoji} {i}. {person.name} - {shared_count} shared interest{'s' if shared_count != 1 else ''}{Style.RESET_ALL}")
        
        if shared_count > 0:
            print(f"{Fore.WHITE}   Shared: {', '.join(sorted(shared_interests))}{Style.RESET_ALL}")
        
        print()
    
    print(f"\n{Fore.CYAN}Legend: 🔥 = 3+ matches | ✨ = 2 matches | 💫 = 1 match | ❌ = No match{Style.RESET_ALL}")

def main():
    print(Fore.RED + "\n\nPlease run the app.py file\n\n" + Style.RESET_ALL)

if __name__ == "__main__":
    main()