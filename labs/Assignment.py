try:
    from helpers import inputs
except:
    inputs = None
from colorama import Fore, Style, init as colorama_init
import requests
from bs4 import BeautifulSoup
from collections import Counter
import re
from datetime import datetime


class Article:
    """Represents a scraped article with its metadata and words"""
    def __init__(self, url, words, title=None):
        self.url = url
        self.words = words
        self.title = title if title else self._extract_title_from_url(url)
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _extract_title_from_url(self, url):
        """Extract a simple title from the URL"""
        # Remove protocol and www
        clean_url = url.replace('https://', '').replace('http://', '').replace('www.', '')
        # Take domain and first part of path
        parts = clean_url.split('/')
        if len(parts) > 1:
            return f"{parts[0]} - {parts[1][:30]}"
        return parts[0]
    
    def get_word_count(self):
        """Return total word count"""
        return len(self.words)
    
    def get_unique_count(self):
        """Return unique word count"""
        return len(set(self.words))
    
    def get_top_words(self, n=10):
        """Return top n most common words"""
        return Counter(self.words).most_common(n)


def run():
    colorama_init(autoreset=True)
    
    # Store articles as objects
    articles = []
    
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
        """Scrape words from a URL and return cleaned word list and title"""
        try:
            # Fetch the webpage with a user-agent header
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Try to get page title
            title_tag = soup.find('title')
            page_title = title_tag.get_text().strip() if title_tag else None
            
            # Remove script and style elements
            for script in soup(['script', 'style', 'nav', 'header', 'footer', 'aside']):
                script.decompose()
            
            # Try to find main content
            paragraphs = soup.find_all(['p', 'article', 'div'])
            text = ' '.join([p.get_text() for p in paragraphs])
            
            # If no paragraphs found, get all text
            if not text.strip():
                text = soup.get_text()
            
            # Clean and split into words
            words = re.findall(r'\b[a-zA-Z]{3,}\b', text)
            words = [word.lower() for word in words]
            
            # Filter out stop words
            filtered_words = [word for word in words if word not in stop_words]
            
            return filtered_words, page_title
            
        except requests.exceptions.RequestException as e:
            print(f"{Fore.RED}Error fetching URL: {e}{Style.RESET_ALL}")
            return [], None
        except Exception as e:
            print(f"{Fore.RED}Error processing article: {e}{Style.RESET_ALL}")
            return [], None
    
    def add_article():
        """Add a new article to the collection"""
        url = input(f"{Fore.CYAN}Enter article URL: {Style.RESET_ALL}")
        
        print(f"{Fore.YELLOW}Scraping article...{Style.RESET_ALL}")
        words, title = scrape_article(url)
        
        if words:
            article = Article(url, words, title)
            articles.append(article)
            print(f"{Fore.GREEN}✓ Added article: {article.title}{Style.RESET_ALL}")
            print(f"{Fore.GREEN}  {len(words)} words extracted{Style.RESET_ALL}\n")
        else:
            print(f"{Fore.RED}No words extracted from article.{Style.RESET_ALL}\n")
        
        choice = input(f"{Fore.CYAN}Enter to continue, X to exit: {Style.RESET_ALL}").strip().upper()
        return choice != 'X'
    
    def view_all_articles():
        """Display all scraped articles with statistics"""
        inputs.clear_console()
        
        if not articles:
            print(f"{Fore.RED}No articles added yet!{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        print(f"{Fore.CYAN}{Style.BRIGHT}=== ARTICLE LIBRARY ({len(articles)} articles) ==={Style.RESET_ALL}\n")
        
        for i, article in enumerate(articles, 1):
            print(f"{Fore.YELLOW}{i}. {article.title}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}   URL: {article.url[:60]}...{Style.RESET_ALL}")
            print(f"{Fore.WHITE}   Words: {article.get_word_count()} | Unique: {article.get_unique_count()}{Style.RESET_ALL}")
            print(f"{Fore.WHITE}   Added: {article.timestamp}{Style.RESET_ALL}\n")
        
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def compare_articles():
        """Compare two articles and show common/unique keywords"""
        inputs.clear_console()
        
        if len(articles) < 2:
            print(f"{Fore.RED}Need at least 2 articles to compare!{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}Currently have {len(articles)} article(s).{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        print(f"{Fore.CYAN}{Style.BRIGHT}=== ARTICLE COMPARISON ==={Style.RESET_ALL}\n")
        
        # Show available articles
        print(f"{Fore.MAGENTA}Select two articles to compare:{Style.RESET_ALL}\n")
        for i, article in enumerate(articles, 1):
            print(f"{Fore.YELLOW}{i}. {article.title}{Style.RESET_ALL}")
        
        print()
        article1_idx = inputs.get_int_in_range(f"{Fore.CYAN}Select first article: {Style.RESET_ALL}", 1, len(articles)) - 1
        article2_idx = inputs.get_int_in_range(f"{Fore.CYAN}Select second article: {Style.RESET_ALL}", 1, len(articles)) - 1
        
        if article1_idx == article2_idx:
            print(f"\n{Fore.RED}Please select two different articles!{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        article1 = articles[article1_idx]
        article2 = articles[article2_idx]
        
        inputs.clear_console()
        
        # Calculate common and unique words
        words1_counter = Counter(article1.words)
        words2_counter = Counter(article2.words)
        
        words1_set = set(article1.words)
        words2_set = set(article2.words)
        
        common_words = words1_set & words2_set
        unique_to_1 = words1_set - words2_set
        unique_to_2 = words2_set - words1_set
        
        # Get common words with combined frequency
        common_word_freq = []
        for word in common_words:
            total_freq = words1_counter[word] + words2_counter[word]
            common_word_freq.append((word, total_freq, words1_counter[word], words2_counter[word]))
        
        # Sort by total frequency
        common_word_freq.sort(key=lambda x: x[1], reverse=True)
        
        # Display comparison results
        print(f"{Fore.CYAN}{Style.BRIGHT}=== COMPARISON RESULTS ==={Style.RESET_ALL}\n")
        print(f"{Fore.GREEN}Article 1: {article1.title}{Style.RESET_ALL}")
        print(f"{Fore.BLUE}Article 2: {article2.title}{Style.RESET_ALL}\n")
        
        # Statistics
        overlap_percentage = (len(common_words) / len(words1_set | words2_set)) * 100
        print(f"{Fore.YELLOW}📊 Statistics:{Style.RESET_ALL}")
        print(f"{Fore.WHITE}   Common keywords: {len(common_words)}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}   Overlap: {overlap_percentage:.1f}%{Style.RESET_ALL}")
        print(f"{Fore.WHITE}   Unique to Article 1: {len(unique_to_1)}{Style.RESET_ALL}")
        print(f"{Fore.WHITE}   Unique to Article 2: {len(unique_to_2)}{Style.RESET_ALL}\n")
        
        # Show top common words
        print(f"{Fore.CYAN}{Style.BRIGHT}🔗 Top Common Keywords (ranked by total frequency):{Style.RESET_ALL}\n")
        
        max_count = common_word_freq[0][1] if common_word_freq else 1
        max_bar_width = 40
        
        for i, (word, total, freq1, freq2) in enumerate(common_word_freq[:15], 1):
            bar_width = int((total / max_count) * max_bar_width)
            bar = '█' * bar_width
            
            # Color based on rank
            if i <= 5:
                color = Fore.GREEN
            elif i <= 10:
                color = Fore.YELLOW
            else:
                color = Fore.BLUE
            
            print(f"{color}{i:2}. {word:15} {Style.RESET_ALL}{color}{bar}{Style.RESET_ALL} {total}")
            print(f"{Fore.WHITE}    Art1: {freq1} | Art2: {freq2}{Style.RESET_ALL}")
        
        # Show unique words
        print(f"\n{Fore.GREEN}{Style.BRIGHT}📄 Unique to Article 1 (top 10):{Style.RESET_ALL}")
        unique1_counter = Counter([w for w in article1.words if w in unique_to_1])
        for i, (word, count) in enumerate(unique1_counter.most_common(10), 1):
            print(f"{Fore.GREEN}   {i:2}. {word:15} ({count}){Style.RESET_ALL}")
        
        print(f"\n{Fore.BLUE}{Style.BRIGHT}📄 Unique to Article 2 (top 10):{Style.RESET_ALL}")
        unique2_counter = Counter([w for w in article2.words if w in unique_to_2])
        for i, (word, count) in enumerate(unique2_counter.most_common(10), 1):
            print(f"{Fore.BLUE}   {i:2}. {word:15} ({count}){Style.RESET_ALL}")
        
        print()
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def view_top_words():
        """Display bar chart of top words across all articles"""
        inputs.clear_console()
        
        if not articles:
            print(f"{Fore.RED}No articles added yet!{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        # Combine all words from all articles
        all_words = []
        for article in articles:
            all_words.extend(article.words)
        
        # Count word frequencies
        word_counts = Counter(all_words)
        top_words = word_counts.most_common(20)
        
        print(f"{Fore.CYAN}{Style.BRIGHT}=== TOP KEYWORDS (All Articles) ==={Style.RESET_ALL}\n")
        print(f"{Fore.WHITE}Total articles: {len(articles)}{Style.RESET_ALL}")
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
            if i <= 5:
                color = Fore.GREEN
            elif i <= 10:
                color = Fore.YELLOW
            else:
                color = Fore.BLUE
            
            print(f"{color}{i:2}. {word:15} {Style.RESET_ALL}{color}{bar}{Style.RESET_ALL} {count}")
        
        print()
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    def remove_article():
        """Remove an article from the collection"""
        inputs.clear_console()
        
        if not articles:
            print(f"{Fore.RED}No articles to remove!{Style.RESET_ALL}\n")
            input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
            return
        
        print(f"{Fore.CYAN}{Style.BRIGHT}=== REMOVE ARTICLE ==={Style.RESET_ALL}\n")
        
        for i, article in enumerate(articles, 1):
            print(f"{Fore.YELLOW}{i}. {article.title}{Style.RESET_ALL}")
        
        print(f"\n{Fore.RED}0. Cancel{Style.RESET_ALL}\n")
        
        choice = inputs.get_int_in_range(f"{Fore.CYAN}Select article to remove: {Style.RESET_ALL}", 0, len(articles))
        
        if choice == 0:
            return
        
        removed = articles.pop(choice - 1)
        print(f"\n{Fore.GREEN}✓ Removed: {removed.title}{Style.RESET_ALL}\n")
        input(f"{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
    
    # Main menu loop
    while True:
        inputs.clear_console()
        print(f"{Fore.CYAN}{Style.BRIGHT}╔══════════════════════════════════════╗")
        print(f"║   ARTICLE KEYWORD ANALYZER v2.0      ║")
        print(f"╚══════════════════════════════════════╝{Style.RESET_ALL}\n")
        
        print(f"{Fore.WHITE}📚 Articles in library: {len(articles)}{Style.RESET_ALL}\n")
        
        print(f"{Fore.MAGENTA}📝 Article Management:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}1. Add article{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}2. View all articles{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}3. Remove article{Style.RESET_ALL}")
        
        print(f"\n{Fore.MAGENTA}📊 Analysis Tools:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}4. Compare two articles{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}5. View top keywords (all articles){Style.RESET_ALL}")
        
        print(f"\n{Fore.MAGENTA}⚙️  System:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}6. Quit{Style.RESET_ALL}\n")
        
        choice = inputs.get_int_in_range(f"{Fore.CYAN}Enter choice [1-6]: {Style.RESET_ALL}", 1, 6)
        
        if choice == 1:
            # Add article with multiple URL support
            continue_adding = True
            while continue_adding:
                inputs.clear_console()
                print(f"{Fore.CYAN}{Style.BRIGHT}=== ADD ARTICLE ==={Style.RESET_ALL}\n")
                print(f"{Fore.WHITE}Current articles: {len(articles)}{Style.RESET_ALL}\n")
                continue_adding = add_article()
                
        elif choice == 2:
            # View all articles
            view_all_articles()
            
        elif choice == 3:
            # Remove article
            remove_article()
            
        elif choice == 4:
            # Compare two articles
            compare_articles()
            
        elif choice == 5:
            # View top words
            view_top_words()
            
        elif choice == 6:
            # Quit
            inputs.clear_console()
            print(f"\n{Fore.GREEN}{Style.BRIGHT}Thank you for using Article Keyword Analyzer!{Style.RESET_ALL}")
            print(f"{Fore.CYAN}Analyzed {len(articles)} article(s) in this session.{Style.RESET_ALL}\n")
            break

def main():
    print(Fore.RED + "\n\nPlease run the app.py file\n\n" + Style.RESET_ALL)

if __name__ == "__main__":
    main()

