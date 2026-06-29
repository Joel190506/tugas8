#   Created by Elshad Karimov on 30/05/2020.
#   Copyright © 2020 AppMillers. All rights reserved.


class Node:
    def __init__(self, value=None):       # Konstruktor class Node
        self.value = value                # Menyimpan nilai/data node
        self.next = None                  # Menyimpan alamat node berikutnya
    
    def __str__(self):
        return str(self.value)            # Mengembalikan nilai node dalam bentuk string

class LinkedList:
    def __init__(self):
        self.head = None                  # Node pertama pada Linked List
        self.tail = None                  # Node terakhir pada Linked List
    
    def __iter__(self):
        curNode = self.head               # Mulai iterasi dari head
        while curNode:                    # Selama node masih ada
            yield curNode                 # Mengembalikan node satu per satu
            curNode = curNode.next        # Berpindah ke node berikutnya

class Queue:
    def __init__(self):
        self.linkedList = LinkedList()    # Membuat Queue menggunakan Linked List
    
    def __str__(self):
        values = [str(x) for x in self.linkedList]  # Mengubah semua node menjadi string
        return ' '.join(values)                     # Menggabungkan semua nilai dengan spasi
    
    def enqueue(self, value):
        newNode = Node(value)            # Membuat node baru
        if self.linkedList.head == None: # Jika Queue masih kosong
            self.linkedList.head = newNode   # Head menunjuk node baru
            self.linkedList.tail = newNode   # Tail juga menunjuk node baru
        else:
            self.linkedList.tail.next = newNode  # Node terakhir dihubungkan ke node baru
            self.linkedList.tail = newNode       # Tail dipindahkan ke node baru
    
    def isEmpty(self):
        if self.linkedList.head == None: # Mengecek apakah head kosong
            return True                  # Queue kosong
        else:
            return False                 # Queue berisi data
    
    def dequeue(self):
        if self.isEmpty():               # Jika Queue kosong
            return "There is not any node in the Queue"  # Menampilkan pesan
        else:
            tempNode = self.linkedList.head   # Menyimpan node pertama
            if self.linkedList.head == self.linkedList.tail: # Jika hanya ada satu node
                self.linkedList.head = None   # Head dikosongkan
                self.linkedList.tail = None   # Tail dikosongkan
            else:
                self.linkedList.head = self.linkedList.head.next # Head berpindah ke node berikutnya
            return tempNode              # Mengembalikan node yang dihapus
    
    def peek(self):
        if self.isEmpty():               # Jika Queue kosong
            return "There is not any node in the Queue"
        else:
            return self.linkedList.head  # Mengembalikan node paling depan tanpa menghapus
    
    def delete(self):
        self.linkedList.head = None      # Menghapus seluruh Queue dengan mengosongkan head
        self.linkedList.tail = None      # Mengosongkan tail




custQueue = Queue()          # Membuat objek Queue bernama custQueue
custQueue.enqueue(1)         # Menambahkan angka 1 ke belakang Queue
custQueue.enqueue(2)         # Menambahkan angka 2 ke belakang Queue
custQueue.enqueue(3)         # Menambahkan angka 3 ke belakang Queue

print(custQueue)             # Menampilkan isi Queue: 1 2 3
print(custQueue.peek())      # Menampilkan elemen paling depan (1) tanpa menghapusnya
print(custQueue)             # Menampilkan Queue lagi, tetap: 1 2 3