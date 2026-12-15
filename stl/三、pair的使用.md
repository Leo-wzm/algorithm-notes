`pair` 是一个简单的数据结构，用于存储一对数据。`pair` 可以用于存储两个相关联的数据，通常用于返回多个值或者在映射等结构中作为键值对使用。
***
### 1. 定义和初始化
```cpp
#include <utility>  // 引入pair定义所在的头文件
int main() {
    // 定义一个pair，存储一个int和一个string
    pair<int, string> p1 = {1, "apple"};

    // 使用构造函数
    pair<int, int> p2(10, 20);
}
```

```cpp
// 比较常用的方法：
#include<iostream>
#include<vector>
typedef pair<int,int> PII;
PII[N]   // pair数组
vector<PII> a    // 类型为pair的vector数组
```
### 2. 访问元素
```cpp
// 只要知道访问是first和second即可

int a = p1.first;   // 访问pair的第一个元素
string b = p1.second;  // 访问pair的第二个元素
```
