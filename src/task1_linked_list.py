from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, Iterable, List


@dataclass
class Node:
    value: int
    next: Optional["Node"] = None


class LinkedList:
    """Singly linked list implementation."""
    def __init__(self, values: Optional[Iterable[int]] = None) -> None:
        self.head: Optional[Node] = None
        if values:
            for v in values:
                self.append(v)

    def append(self, value: int) -> None:
        """Append value to the end of the list."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        cur = self.head
        while cur.next is not None:
            cur = cur.next
        cur.next = new_node

    def to_list(self) -> List[int]:
        """Convert linked list to Python list of values."""
        out: List[int] = []
        cur = self.head
        while cur is not None:
            out.append(cur.value)
            cur = cur.next
        return out

    def reverse_in_place(self) -> None:
        """Reverse list by changing links between nodes."""
        prev: Optional[Node] = None
        cur = self.head
        while cur is not None:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        self.head = prev

    # ---------- Merge sort for linked list ----------
    @staticmethod
    def _split(head: Optional[Node]) -> tuple[Optional[Node], Optional[Node]]:
        """Split list into two halves using slow/fast pointers."""
        if head is None or head.next is None:
            return head, None

        slow = head
        fast = head.next
        while fast is not None and fast.next is not None:
            slow = slow.next  # type: ignore[assignment]
            fast = fast.next.next

        mid = slow.next  # type: ignore[union-attr]
        slow.next = None  # cut
        return head, mid

    @staticmethod
    def _merge_sorted(a: Optional[Node], b: Optional[Node]) -> Optional[Node]:
        """Merge two sorted linked lists (by value)."""
        dummy = Node(0)
        tail = dummy

        while a is not None and b is not None:
            if a.value <= b.value:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        tail.next = a if a is not None else b
        return dummy.next

    @classmethod
    def _merge_sort(cls, head: Optional[Node]) -> Optional[Node]:
        """Recursively sort linked list using merge sort."""
        if head is None or head.next is None:
            return head

        left, right = cls._split(head)
        left_sorted = cls._merge_sort(left)
        right_sorted = cls._merge_sort(right)
        return cls._merge_sorted(left_sorted, right_sorted)

    def sort(self) -> None:
        """Sort linked list using merge sort."""
        self.head = self._merge_sort(self.head)


def merge_two_sorted_lists(l1: LinkedList, l2: LinkedList) -> LinkedList:
    """Merge two sorted LinkedLists into one sorted LinkedList."""
    merged_head = LinkedList._merge_sorted(l1.head, l2.head)
    result = LinkedList()
    result.head = merged_head
    return result


def main() -> None:
    print("=== Task 1: Singly Linked List ===")

    ll = LinkedList([4, 2, 5, 3, 1, 3])
    print("Original:", ll.to_list())

    ll.reverse_in_place()
    print("Reversed:", ll.to_list())

    ll.sort()
    print("Sorted:", ll.to_list())

    a = LinkedList([1, 3, 5, 7])
    b = LinkedList([2, 3, 6, 8, 9])
    merged = merge_two_sorted_lists(a, b)
    print("Merged sorted lists:", merged.to_list())


if __name__ == "__main__":
    main()