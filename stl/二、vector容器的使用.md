`vector` 是一个动态数组容器，能够在运行时自动调整大小。它能够高效地进行随机访问和尾部插入，常用于需要频繁访问元素或动态增删元素的场景。
***
### 1. 定义和初始化
```cpp
#include <vector>
int main() {
    // 定义一个空的vector，存储int类型元素
    vector<int> v;

    // 使用初始化列表进行初始化
    vector<int> v1 = {1, 2, 3, 4};

    // 指定大小并初始化元素
    vector<int> v2(5, 10);  // 创建一个包含5个元素，每个元素的值为10的vector

    // 定义一个指定大小的空vector，大小为n
    int n = 5;
    vector<int> v3(n);
}
```
***
### 2. 常用操作
#### 2.1 添加元素
```cpp
v.push_back(6);  // 在尾部添加元素6
v.insert(v.begin() + 1, 7);  // 在指定位置插入元素7
```
#### 2.2 删除元素
```cpp
v.pop_back();  // 删除尾部元素
v.erase(v.begin() + 1);  // 删除指定位置的元素
v.clear();  // 清空所有元素
```
#### 2.3 访问元素
```cpp
int x = v[2];  // 通过索引访问元素
int y = v.at(3);  // 使用at()进行访问，越界会抛出异常
int z = v.front();  // 访问第一个元素
int w = v.back();  // 访问最后一个元素
```
#### 2.4 大小
```cpp
int size = v.size();  // 获取当前元素数量
v.reserve(20);  // 扩容，保留至少20个元素的空间
```
#### 2.5 遍历元素
```cpp
for (int val : v) {
    cout << val << " ";
}

for (auto it = v.begin(); it != v.end(); ++it) {
    cout << *it << " ";
}
```
#### 2.5 判断两个vector是否相同
在 C++ 里，当 `vector` 的元素类型支持 `==` 运算符时，`vector` 之间可以直接使用 `==` 进行比较。这种比较会逐个检查两个 `vector` 的元素是否相同，只有当元素数量以及对应位置的元素全都一样时，才会返回 `true`。
```cpp
vector<int> a;
vector<int> b;

if(a == b){
	cout<<"a、b相同";
}
```
***
### 3. 遇到的特殊情况
#### 3.1 特殊问题1：
对vector容器进行排序，应该是：
```cpp
vector<int> a;
sort(a.begin(),a.end())
```
而不是：
```cpp
sort(a,a+a.size())          // 错错错错错错！！！！！！
```
#### 3.2 特殊问题2：
当vector中是pair类型：
```cpp
vector<PII> a;
```
进行输入时，应该这样写：
```cpp
int l,r;
cin>>l>>r;
a.push_back({l,r});
```
而不能直接写：
```cpp
cin>>a[i].first>>a[i].second;       // 错错错错错错！！！！！
```
***
