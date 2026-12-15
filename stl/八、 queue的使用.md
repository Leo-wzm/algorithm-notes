## C++ STL 容器之 queue 使用指南

### 简介

`queue` 是 C++ STL 提供的一种容器适配器，它实现了队列（先进先出，FIFO）的数据结构。队列的主要操作包括在队尾插入元素、在队首删除元素以及访问队首元素等。

### 基本用法

#### 包含头文件


```cpp
#include <queue>
```

#### 定义队列


```cpp
std::queue<int> q; // 定义一个存储 int 类型的队列
```

#### 常用操作

##### 1. 入队


```cpp
q.push(10); // 将元素 10 插入到队尾
```

##### 2. 出队


```cpp
q.pop(); // 删除队首元素，注意：此操作不返回被删除的元素
```

##### 3. 访问队首元素


```cpp
int frontElement = q.front(); // 获取队首元素
```

##### 4. 访问队尾元素


```cpp
int backElement = q.back(); // 获取队尾元素
```

##### 5. 判断队列是否为空


```cpp
if (q.empty()) {
    std::cout << "队列为空" << std::endl;
}
```

##### 6. 获取队列大小


```cpp
size_t size = q.size(); // 返回队列中元素的个数
```

### 示例代码

#### 示例 1：基本操作

```cpp
#include <iostream>
#include <queue>

int main() {
    std::queue<int> q;

    // 入队
    q.push(1);
    q.push(2);
    q.push(3);

    // 输出队列大小
    std::cout << "队列大小: " << q.size() << std::endl;

    // 访问队首和队尾元素
    std::cout << "队首元素: " << q.front() << std::endl;
    std::cout << "队尾元素: " << q.back() << std::endl;

    // 出队
    q.pop();

    // 再次访问队首元素
    std::cout << "出队后队首元素: " << q.front() << std::endl;

    return 0;
}
```

#### 示例 2：遍历队列


```cpp
#include <iostream>
#include <queue>

int main() {
    std::queue<int> q;

    // 入队
    for (int i = 1; i <= 5; ++i) {
        q.push(i);
    }

    // 遍历队列
    std::cout << "队列元素: ";
    while (!q.empty()) {
        std::cout << q.front() << " ";
        q.pop();
    }
    std::cout << std::endl;

    return 0;
}
```

