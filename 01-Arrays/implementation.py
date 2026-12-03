class DynamicArray:
    """
    A dynamic array implementation that automatically resizes when the capacity is reached.
    """
    def __init__(
            self,
            capacity: int = 2
    ):

        ## === Initialization ===
        self.capacity = capacity
        self.size = 0
        self.data = [None] * self.capacity

    def __len__(self):
        """
        Returns the number of elements in the dynamic array.
        """
        return self.size

    def resize(self, new_capacity: int):
        """
        Resizes the internal storage of the dynamic array to the new capacity.
        """

        ## === Resize the internal storage ===
        new_data = [None] * new_capacity

        ## === Copy the existing elements to the new storage ===
        for i in range(self.size):
            new_data[i] = self.data[i]

        ## === Update the internal storage and capacity ===
        self.data = new_data
        self.capacity = new_capacity

    def append(self, value):
        """
        Appends a new element to the end of the dynamic array. If the current size reaches the capacity, it resizes the array.
        """

        ## === If the array is full, resize it ===
        if self.size == self.capacity:
            self.resize(self.capacity * 2)

        ## === Add the new element to the end of the array ===
        self.data[self.size] = value
        self.size += 1

    def get(self, index: int):
        """
        Returns the element at the specified index. Raises an IndexError if the index is out of bounds.
        """

        ## === Check if the index is within bounds ===
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")

        ## === Return the element at the specified index ===
        return self.data[index]

    def set(self, index: int, value: any):
        """
        Sets the element at the specified index to the given value. Raises an IndexError if the index is out of bounds.
        """

        ## === Check if the index is within bounds ===
        if index < 0 or index >= self.size:
            raise IndexError("Index out of bounds")

        ## === Set the value at the specified index ===
        self.data[index] = value

    def pop(self):
        """
        Removes and returns the last element in the array. Raises an IndexError if the array is empty.
        """

        ## === Check if the array is empty ===
        if self.size == 0:
            raise IndexError("Array is empty.")

        ## === Get the last element and remove it from the array ===
        value = self.data[self.size - 1]
        self.size -= 1

        return value

    