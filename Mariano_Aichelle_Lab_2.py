# Node Class
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Create first node
head = Node('Buksan Mo by Willie Revillame')


# Traverse
def traverseLinkedList():
    current = head
    while current:
        print(current.data, end=" -> ")
        current = current.next
    print("None")


# Insert at Beginning
def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)

    newNode.next = head
    head = newNode


# Calls (Beginning)
insertNodeAtTheBeginning('Ale by The Bloomfields')
insertNodeAtTheBeginning('Close To You by Carpenters')
insertNodeAtTheBeginning('Patutunguhan by Cup of Joe')


# Insert at End
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)

    if head is None:
        head = newNode
    else:
        current = head
        while current.next:
            current = current.next
        current.next = newNode


# Calls (End)
insertNodeAtTheEnd('Babaero by hev')
insertNodeAtTheEnd('Paninindigan by Ben&Ben')


# Insert After Given Node
def insertNodeAfterGivenNode(data, node):
    global head
    newNode = Node(data)

    current = head

    # Find the node
    while current and current.data != node:
        current = current.next

    if current is None:
        print(f'The node "{node}" does not exist')
        return

    newNode.next = current.next
    current.next = newNode


# Calls (Middle)
insertNodeAfterGivenNode('Jumbo Hotdog', 'Close To You by Carpenters')
insertNodeAfterGivenNode('Sun and Moon', 'Patutunguhan by Cup of Joe')


# Final Output
traverseLinkedList()