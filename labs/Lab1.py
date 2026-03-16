import json
from colorama import Fore, Style, init
try:
    from helpers import inputs
except:
    inputs = None

# Initialize colorama for Windows support
init(autoreset=True)


class Task:
    def __init__(self, name, is_complete=False):
        self.name = name
        self.is_complete = is_complete
    
    def __str__(self):
        status = " "
        if self.is_complete:
            status = "x"
            return f"{Fore.GREEN}[{status}] {self.name}{Style.RESET_ALL}"
        else:
            return f"{Fore.YELLOW}[{status}] {self.name}{Style.RESET_ALL}"

def run():
    tasks = []

    def load_data():
        data_file = open("labs/data/tasks.json")

        data = json.load(data_file) # converted json to python

        data_file.close()

        # for d in data:
        #     print(d)

        for dict in data:
            tasks.append( Task(dict['name'], dict['is_complete']) )

    def list_tasks():
        for i, t in enumerate(tasks):
            print(f"{i + 1 }, {t}")

    def add_task():
        name = input(f"{Fore.CYAN}What is the task: {Style.RESET_ALL}")
        tasks.insert(0, Task(name))

    def update_task():
        task_index = inputs.get_int_in_range(f"{Fore.CYAN}Enter a task number: {Style.RESET_ALL}", 1, len(tasks)) - 1
        tasks[task_index].is_complete = not tasks[task_index].is_complete


    def save_data():
        data_file = open("labs/data/tasks.json", "w")

        data_dict = []
        for t in tasks:
            dict_to_add = {"name": t.name, "is_complete": t.is_complete}
            data_dict.append(dict_to_add)

        json.dump(data_dict, data_file, indent=4)

        data_file.close()

    load_data()

    while True:
        inputs.clear_console()
        print(f"{Fore.CYAN}{Style.BRIGHT}=== TASK MANAGER ==={Style.RESET_ALL}\n")
        list_tasks()
        print(f"\n{Fore.MAGENTA}1. Add Task")
        print(f"{Fore.MAGENTA}2. Update Task")
        print(f"{Fore.MAGENTA}3. Save and Exit{Style.RESET_ALL}")
        choice = inputs.get_int_in_range(f"{Fore.CYAN}Choose an option: {Style.RESET_ALL}", 1, 3)
        
        if choice == 1:
            add_task()
        elif choice == 2:
            update_task()
        elif choice == 3:
            save_data()
            break

    load_data()


def main():
    print('please run the app.py file')

if __name__ == "__main__":
    main()
