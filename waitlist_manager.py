# Create a Node class to represent each customer in the waitlist
class Node:
    def __init__(self, name):
        self.name = name
        self.next = None


# Create a LinkedList class to manage the waitlist
class LinkedList:
    def __init__(self):
        self.head = None

    def add_front(self, name):
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node
        print(f"{name} added to the front of the waitlist.")

    def add_end(self, name):
        new_node = Node(name)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        print(f"{name} added to the end of the waitlist.")

    def remove(self, name):
        current = self.head
        previous = None

        while current:
            if current.name == name:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                print(f"Removed {name} from the waitlist.")
                return
            previous = current
            current = current.next

        print(f"{name} not found in the waitlist.")

    def print_list(self):
        if not self.head:
            print("The waitlist is empty.")
        else:
            current = self.head
            print("Current waitlist:")
            while current:
                print(f"- {current.name}")
                current = current.next

def waitlist_generator():
    waitlist = LinkedList()


    # Create a new linked list instance
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            waitlist.add_front(name)
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            waitlist.add_end(name)
            

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            waitlist.remove(name) 
            
            
        elif choice == "4":
            print("Current waitlist:")
            # Print out the entire linked list using the print_list method.
            waitlist.print_list()
            
            
        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
waitlist_generator()

'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
- What role does the head play?
- When might a real engineer need a custom list like this?
'''
#How I made this program work is that each customer is stored in a node. This node's purpose is to 
#hold the name and reference whoever is in line next. With a variable called head, the LinkedList 
#class keeps track of the first customer. The head is updated when a new person is brought to the 
#front. When someone is added to the end, we go through the list until the last person is found, 
#and we put in the new one.
#The head is like how a person works. For most people, the human head is considered the "starting point" 
#to a person so that we can identify them. Without the head, the hair, features, and such, we have barely 
#anything to go by. The same goes for the coding head. Without it, we wouldn't know where the list would 
#begin and how to find it. 
#Engineers may find a custom linked list useful when they have a project with a lot of variable data. 
#This list is exceptionally useful as it doesn't move any of the information around as it's edited, which 
#is preferred for some projects. Because of this project, I was able to understand linked lists and how 
#they function. This is a real-world concept that will enhance my learning and add to my list of skills for the future. 