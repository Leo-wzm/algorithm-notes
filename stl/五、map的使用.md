`map` 是 C++ 标准模板库（STL）中的一种关联式容器，用于存储**键值对（key-value pairs）**，并根据**键（key）自动排序**。它提供高效的插入、删除和查找操作，底层实现为**红黑树**。
### 1. 定义与初始化
```cpp
#include <map>  // 所需头文件

// 定义格式：
map<KeyType, ValueType> m;

map<int, string> m; // 键是 int，值是 string
// 这里键和值都是可以进行修改的
```
### 2. 常用操作
#### 2.1 插入
```cpp
// 1. 直接赋值
m[1] = "One"; // 插入键值对 (1, "One")
m[2] = "Two"; // 插入键值对 (2, "Two")
// 如果插入的键不存在，会自动创建并插入元素;

// 2. insert插入
m.insert({3, "Three"});
m.insert(make_pair(4, "Four"));
```
#### 2.2 访问元素
```cpp
// 直接正常访问就可以
cout << m[1] << endl; // 输出 "One"
```
#### 2.4 删除元素
```cpp
// 1. 按键删除
m.erase(1); // 删除键为 1 的元素

// 2. 按迭代器删除

// !!! 这个find函数很重要
auto it = m.find(2); // 找到键为 2 的元素
// !!!
if (it != m.end()) {
    m.erase(it); // 删除该元素
}
```
#### 2.5 查找元素
```cpp
auto it = m.find(3);
if (it != m.end()) {
    cout << "找到: " << it->first << " -> " << it->second << endl;
} else {
    cout << "未找到键 3" << endl;
}
```
#### 2.6 迭代操作
```cpp
// 1. 循环操作
for (auto &pair : m) {
    cout << pair.first << " -> " << pair.second << endl;
}

// 2. 使用迭代器
for (auto it = m.begin(); it != m.end(); ++it) {
    cout << it->first << " -> " << it->second << endl;
}
```
