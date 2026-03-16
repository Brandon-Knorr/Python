try:
    from helpers import inputs
except:
    inputs = None
from colorama import Fore, Style, init as colorama_init
import requests
from bs4 import BeautifulSoup
from collections import Counter
import re

def run():
    colorama_init(autoreset=True)
    
    # Store all words from all articles
    all_words = []
    
    # Common stop words to ignore
    stop_words = {
        'the', 'be', 'to', 'of', 'and', 'a', 'in', 'that', 'have', 'i',
        'it', 'for', 'not', 'on', 'with', 'he', 'as', 'you', 'do', 'at',
        'this', 'but', 'his', 'by', 'from', 'they', 'we', 'say', 'her', 'she',
        'or', 'an', 'will', 'my', 'one', 'all', 'would', 'there', 'their',
        'what', 'so', 'up', 'out', 'if', 'about', 'who', 'get', 'which', 'go',
        'me', 'when', 'make', 'can', 'like', 'time', 'no', 'just', 'him', 'know',
        'take', 'people', 'into', 'year', 'your', 'good', 'some', 'could', 'them',
        'see', 'other', 'than', 'then', 'now', 'look', 'only', 'come', 'its', 'over',
        'think', 'also', 'back', 'after', 'use', 'two', 'how', 'our', 'work', 'first',
        'well', 'way', 'even', 'new', 'want', 'because', 'any', 'these', 'give', 'day',
        'most', 'us', 'is', 'was', 'are', 'been', 'has', 'had', 'were', 'said', 'did',
        'having', 'may', 'should', 'am', 'being', 'more', 'very', 'such', 'here', 'much'
    }
    
    def scrape_article(url):
        """Scrape words from a URL and return cleaned word list"""
        try:
            # Fetch the webpage
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove script and style elements
            for script in soup(['script', 'style', 'nav', 'header', 'footer', 'aside']):
                script.decompose()
            
            text = soup.get_text()
            
            # Clean and split into words that are at least 3 letters in length using this regex
            words = re.findall(r'\b[a-z]{3,}\b', text.lower())
            
            # Filter out stop words
            filtered_words = [word for word in words if word not in stop_words]
            
            return filtered_words
            
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}Error fetching URL: {e}{Style.RESET_ALL}")
            return []
        except Exception as e:
            print(f"{Fore.RED}Error processing article: {e}{Style.RESET_ALL}")
            return []
    
    def add_article():
    
        url = input(f"{Fore.CYAN}Enter article URL: {Style.RESET_ALL}")
        
        print(f"{Fore.YELLOW}Scraping article...{Style.RESET_ALL}")
        words = scrape_article(url)
        
        if words:
            all_words.extend(words)
            print(f"{Fore.GREEN}Added {len(words)} words from article.{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.RED}No words extracted from article.{Style.RESET_ALL}\n")
        
        choice = input(f"{Fore.CYAN}Enter to continue, X to exit: {Style.RESET_ALL}").strip().upper()
        return choice != 'X'
    
    def view_top_words():
     
        inputs.clear_console()
        
        if not all_words:
            print(f"{Fore.RED}No articles added yet!{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        # Count word frequencies
        word_counts = Counter(all_words)
        top_words = word_counts.most_common(15)
        
        print(f"{Fore.CYAN}{Style.BRIGHT}=== TOP KEYWORDS ==={Style.RESET_ALL}\n")
        print(f"{Fore.WHITE}Total words analyzed: {len(all_words)}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}Unique words: {len(word_counts)}{Style.RESET_ALL}\n")
        
        # Find max count for scaling
        max_count = top_words[0][1] if top_words else 1
        max_bar_width = 50
        
        # Display bar chart
        for i, (word, count) in enumerate(top_words, 1):
          
            bar_width = int((count / max_count) * max_bar_width)
            bar = '█' * bar_width
            
            # Color code based on rank
            if i <= 3:
                color = Fore.GREEN
            elif i <= 7:
                color = Fore.YELLOW
            else:
                color = Fore.BLUE
            
            print(f"{color}{i:2}. {word:15} {Style.RESET_ALL}{color}{bar}{Style.RESET_ALL} {count}")
        
        print()
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    # Main menu loop
    while True:
        inputs.clear_console()
        print(f"{Fore.CYAN}{Style.BRIGHT}=== Batch Keyword Analyzer ==={Style.RESET_ALL}\n")
        print(f"{Fore.MAGENTA}1. Add article words")
        print(f"2. View top words")
        print(f"3. Quit{Style.RESET_ALL}\n")
        
        choice = inputs.get_int_in_range(f"{Fore.CYAN}Enter choice: {Style.RESET_ALL}", 1, 3)
        
        if choice == 1:
            continue_adding = True
            while continue_adding:
                inputs.clear_console()
                print(f"{Fore.CYAN}{Style.BRIGHT}=== Batch Keyword Analyzer ==={Style.RESET_ALL}\n")
                print(f"{Fore.MAGENTA}1. Add article words")
                print(f"2. View top words")
                print(f"3. Quit{Style.RESET_ALL}\n")
                print(f"{Fore.CYAN}Enter choice: {Style.RESET_ALL}1")
                continue_adding = add_article()
        elif choice == 2:
            view_top_words()
        elif choice == 3:
            print(f"\n{Fore.GREEN}Thanks for using Keyword Analyzer!{Style.RESET_ALL}\n")
            break

def main():
    print(Fore.RED + "\n\nPlease run the app.py file\n\n" + Style.RESET_ALL)

if __name__ == "__main__":
    main()

