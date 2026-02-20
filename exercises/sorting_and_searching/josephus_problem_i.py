from queue import Queue

if __name__ == '__main__':

    n = int(input())
    q = Queue(maxsize=n)
    flag = False

    for i in range(n):
        q.put(i+1)

    while not q.empty():
        front = q.get()
        if flag:
            print(front, end=' ')
        else:
            q.put(front)
        flag = not flag
