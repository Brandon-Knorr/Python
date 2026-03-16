try:
    from helpers import inputs
except:
    inputs = None
from colorama import Fore, Style, init as colorama_init
from wonderwords import RandomWord

def run():
    colorama_init(autoreset=True)

    rw = RandomWord()
    answer = rw.word(word_max_length=5, word_min_length=5)
    print(f"{Fore.MAGENTA}Answer: {answer}{Style.RESET_ALL}")  # For testing - remove in production

    max_guesses = 6
    guess_count = 0
    guesses = []
    
    print(f"\n{Fore.CYAN}{Style.BRIGHT}=== WORDLE ==={Style.RESET_ALL}")
    print(f"{Fore.CYAN}Guess the 5-letter word in {max_guesses} tries!{Style.RESET_ALL}\n")
    
    while guess_count < max_guesses:
        guess = inputs.get_letters(f'{Fore.CYAN}Guess {guess_count + 1}/{max_guesses}: {Style.RESET_ALL}')
      
        if len(guess) != 5:
            print(f"{Fore.RED}Please enter exactly 5 letters!{Style.RESET_ALL}")
            continue
        
        guess = guess.lower()
        guess_count += 1
        
       
        colored_guess = ""
        answer_letters = list(answer.lower())
        guess_letters = list(guess)
        
       
        result = [None] * 5
        temp_answer = list(answer.lower())
        
        for i in range(5):
            if guess_letters[i] == answer_letters[i]:
                result[i] = 'green'
                temp_answer[i] = None  # Mark as used
        
        
        for i in range(5):
            if result[i] is None: 
                if guess_letters[i] in temp_answer:
                    result[i] = 'yellow'
                    temp_answer[temp_answer.index(guess_letters[i])] = None  # Mark as used
                else:
                    result[i] = 'gray'
        
        # Build the colored string
        for i in range(5):
            if result[i] == 'green':
                colored_guess += f"{Fore.GREEN}{Style.BRIGHT}{guess_letters[i].upper()}{Style.RESET_ALL}"
            elif result[i] == 'yellow':
                colored_guess += f"{Fore.YELLOW}{Style.BRIGHT}{guess_letters[i].upper()}{Style.RESET_ALL}"
            else:
                colored_guess += f"{Fore.WHITE}{Style.DIM}{guess_letters[i].upper()}{Style.RESET_ALL}"
        
        guesses.append(colored_guess)
        
       
        print()
        for g in guesses:
            print(f"  {g}")
        print()
        
      
        if guess == answer.lower():
            print(f"{Fore.GREEN}{Style.BRIGHT} Congratulations! You guessed it in {guess_count} tries!{Style.RESET_ALL}\n")
            break
    else:
    
        print(f"{Fore.RED}{Style.BRIGHT}Game Over! The word was: {answer.upper()}{Style.RESET_ALL}\n")





def main():
    print(Fore.RED + "\n\nPlease run the app.py file\n\n" + Style.RESET_ALL)

if __name__ == "__main__":
    main()