`unordered_map` 是 C++ 标准模板库（STL）提供的关联式容器，用于存储键值对（key-value），底层通过**哈希表**实现，提供快速的查找、插入和删除功能。它的关键特点是元素的存储顺序是无序的。
### 1. 定义与初始化
```cpp
#include <unordered_map>   // 头文件
// 定义模板
unordered_map<KeyType, ValueType> map_name;

unordered_map<int, string> umap; // 键为 int，值为 string
// 当然也可以键为string

```
### 2. 常用操作
#### 2.1 插入元素
```cpp
// 正常插入
umap[1] = "One";
umap[2] = "Two";
umap[3] = "Three";

// insert插入
umap.insert({4, "Four"});
umap.insert(make_pair(5, "Five"));
```
#### 2.2 查找元素
```cpp
// 这个find函数很重要
auto it = umap.find(2);
if (it != umap.end()) {
    cout << "Found: " << it->second << endl;
} else {
    cout << "Key not found" << endl;
}
```
#### 2.3 删除元素
```cpp
// 删除指定键
umap.erase(2); // 删除键为 2 的元素
```
#### 2.4 遍历元素
```cpp
for (auto p : umap) {
    cout << p.first << ": " << p.second << endl;
}
```
#### 2.5 获取当前元素数量
```cpp
// size()函数
cout << "Size: " << umap.size() << endl;
```
#### 2.6 清空哈希表
```cpp
// clear()函数
umap.clear();
```