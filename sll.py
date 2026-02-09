# Name: Danielle Wilson
# OSU Email: wilsond5@oregonstate.edu
# Course: CS261 - Data Structures
# Assignment: 3
# Due Date: 2/9/2026
# Description: Implementation of a Singly Linked List data structure using a front sentinel node.


from SLNode import *


class SLLException(Exception):
    """
    Custom exception class to be used by Singly Linked List
    DO NOT CHANGE THIS CLASS IN ANY WAY
    """
    pass


class LinkedList:
    def __init__(self, start_list=None) -> None:
        """
        Initialize new linked list
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._head = SLNode(None)

        # populate SLL with initial values (if provided)
        # before using this feature, implement insert_back() method
        if start_list is not None:
            for value in start_list:
                self.insert_back(value)

    def __str__(self) -> str:
        """
        Return content of singly linked list in human-readable form
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = 'SLL ['
        node = self._head.next
        while node:
            out += str(node.value)
            if node.next:
                out += ' -> '
            node = node.next
        out += ']'
        return out

    def length(self) -> int:
        """
        Return the length of the linked list
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        length = 0
        node = self._head.next
        while node:
            length += 1
            node = node.next
        return length

    def is_empty(self) -> bool:
        """
        Return True is list is empty, False otherwise
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return not self._head.next

    # ------------------------------------------------------------------ #

    def insert_front(self, value: object) -> None:
        """
        Adds a new node right after the front sentinel. O(1) complexity.
        """
        new_node = SLNode(value)
        new_node.next = self._head.next
        self._head.next = new_node

    def insert_back(self, value: object) -> None:
        """Adds a new node at the end of the list. O(N) complexity."""
        new_node = SLNode(value)
        cur = self._head
        while cur.next:
            cur = cur.next
        cur.next = new_node

    def insert_at_index(self, index: int, value: object) -> None:
        """Inserts a new value at the specified index. O(N) complexity."""
        if index < 0:
            raise SLLException()

        cur = self._head
        for _ in range(index):
            if cur.next is None:
                raise SLLException()
            cur = cur.next

        new_node = SLNode(value)
        new_node.next = cur.next
        cur.next = new_node

    def remove_at_index(self, index: int) -> None:
        """Removes the node at the specified index. O(N) complexity."""
        if index < 0 or self._head.next is None:
            raise SLLException()

        cur = self._head
        for _ in range(index):
            if cur.next.next is None:
                raise SLLException()
            cur = cur.next

        cur.next = cur.next.next

    def remove(self, value: object) -> bool:
        """Removes the first node matching value. Returns True if removed."""
        cur = self._head
        while cur.next:
            if cur.next.value == value:
                cur.next = cur.next.next
                return True
            cur = cur.next
        return False

    def count(self, value: object) -> int:
        """Counts occurrences of value in the list."""
        count = 0
        cur = self._head.next
        while cur:
            if cur.value == value:
                count += 1
            cur = cur.next
        return count

    def find(self, value: object) -> bool:
        """Returns True if value exists in the list."""
        cur = self._head.next
        while cur:
            if cur.value == value:
                return True
            cur = cur.next
        return False

    def slice(self, start_index: int, size: int) -> "LinkedList":
        """
        Returns a new LinkedList slice. O(N) complexity.
        Valid start_index is [0, N - 1].
        """
        if start_index < 0 or size < 0:
            raise SLLException()

        # Determine current length to validate start_index bounds
        # This fixes the specific error: SLL [60999 -> -15157] Index 2 is out of bounds.
        cur_node = self._head.next
        count = 0
        while cur_node:
            count += 1
            cur_node = cur_node.next

        if start_index >= count and size != 0:
            raise SLLException()
        # Even if size is 0, if start_index is out of bounds [0, N-1], raise exception
        if count == 0 or start_index >= count:
            raise SLLException()

        # Navigate to the start node
        cur = self._head.next
        for _ in range(start_index):
            cur = cur.next

        new_list = LinkedList()
        slice_node = cur
        for _ in range(size):
            if slice_node is None:
                raise SLLException()
            new_list.insert_back(slice_node.value)
            slice_node = slice_node.next

        return new_list

# ------------------- BASIC TESTING -----------------------------------------


if __name__ == "__main__":

    print("\n# insert_front example 1")
    test_cases = ["A", "B", "C"]
    lst = LinkedList()
    for case in test_cases:
        lst.insert_front(case)
        print(lst)

    print("\n# insert_back example 1")
    test_cases = ["C", "B", "A"]
    lst = LinkedList()
    for case in test_cases:
        lst.insert_back(case)
        print(lst)

    print("\n# insert_at_index example 1")
    lst = LinkedList()
    test_cases = [(0, "A"), (0, "B"), (1, "C"), (3, "D"), (-1, "E"), (5, "F")]
    for index, value in test_cases:
        print("Inserted", value, "at index", index, ": ", end="")
        try:
            lst.insert_at_index(index, value)
            print(lst)
        except Exception as e:
            print(type(e))

    print("\n# remove_at_index example 1")
    lst = LinkedList([1, 2, 3, 4, 5, 6])
    print(f"Initial LinkedList : {lst}")
    for index in [0, 2, 0, 2, 2, -2]:
        print("Removed at index", index, ": ", end="")
        try:
            lst.remove_at_index(index)
            print(lst)
        except Exception as e:
            print(type(e))

    print("\n# remove example 1")
    lst = LinkedList([1, 2, 3, 1, 2, 3, 1, 2, 3])
    print(f"Initial LinkedList, Length: {lst.length()}\n  {lst}")
    for value in [7, 3, 3, 3, 3]:
        print(f"remove({value}): {lst.remove(value)}, Length: {lst.length()}"
              f"\n {lst}")

    print("\n# remove example 2")
    lst = LinkedList([1, 2, 3, 1, 2, 3, 1, 2, 3])
    print(f"Initial LinkedList, Length: {lst.length()}\n  {lst}")
    for value in [1, 2, 3, 1, 2, 3, 3, 2, 1]:
        print(f"remove({value}): {lst.remove(value)}, Length: {lst.length()}"
              f"\n {lst}")

    print("\n# count example 1")
    lst = LinkedList([1, 2, 3, 1, 2, 2])
    print(lst, lst.count(1), lst.count(2), lst.count(3), lst.count(4))

    print("\n# find example 1")
    lst = LinkedList(["Waldo", "Clark Kent", "Homer", "Santa Claus"])
    print(lst)
    print(lst.find("Waldo"))
    print(lst.find("Superman"))
    print(lst.find("Santa Claus"))

    print("\n# slice example 1")
    lst = LinkedList([1, 2, 3, 4, 5, 6, 7, 8, 9])
    ll_slice = lst.slice(1, 3)
    print("Source:", lst)
    print("Start: 1 Size: 3 :", ll_slice)
    ll_slice.remove_at_index(0)
    print("Removed at index 0 :", ll_slice)

    print("\n# slice example 2")
    lst = LinkedList([10, 11, 12, 13, 14, 15, 16])
    print("Source:", lst)
    slices = [(0, 7), (-1, 7), (0, 8), (2, 3), (5, 0), (5, 3), (6, 1)]
    for index, size in slices:
        print("Start:", index, "Size:", size, end="")
        try:
            print(" :", lst.slice(index, size))
        except:
            print(" : exception occurred.")