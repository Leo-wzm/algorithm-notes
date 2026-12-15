`std::string` 是 C++ 标准库提供的用于处理字符串的容器类，它能够自动管理内存，提供了丰富的字符串操作方法，适合各种字符串处理场景。

### 1. 定义和初始化

```cpp
int main() {
    // 定义一个空的 string
    string s;

    // 使用字符串字面量初始化
    string s1 = "Hello";

    // 从另一个 string 复制初始化
    string s2(s1);               ！！重要

    // 使用字符数组初始化
    char arr[] = "World";
    string s3(arr); 

    // 重复字符初始化
    string s4(5, 'a');  // 创建一个包含 5 个 'a' 的 string

    return 0;
}
```

### 2. 常用操作

#### 2.1 添加字符或字符串

```cpp

int main() {
    string s = "Hello";
    s += " World";  // 拼接字符串          ！！重要
    s.append(", C++");  // 追加字符串
    s.push_back('!');  // 在末尾添加单个字符

    cout << s;
    return 0;
}
```

#### 2.2 删除字符或子串

cpp

```cpp

int main() {
    string s = "Hello, World!";
    s.pop_back();  // 删除最后一个字符            ！！重要
    s.erase(5, 2);  // 从索引 5 开始删除 2 个字符
    s.clear();  // 清空字符串

    return 0;
}
```

#### 2.3 访问字符

```cpp

int main() {
    string s = "Hello";
    char c1 = s[0];  // 通过索引访问字符                 ！！重要
    char c2 = s.at(1);  // 使用 at() 访问字符，越界会抛出异常
    char first = s.front();  // 访问第一个字符            ！！ 重要
    char last = s.back();  // 访问最后一个字符            ！！重要

    cout << c1 << " " << c2 << " " << first << " " << last << std::endl;
    return 0;
}
```

#### 2.4 字符串长度和容量

cpp

```cpp


int main() {
    string s = "Hello";
    int length = s.length();  // 获取字符串长度    ！！重要      
    int size = s.size();  // 等同于 length()       ！！重要
    s.reserve(20);  // 预留至少 20 个字符的空间
    s.resize(10, 'x');  // 调整字符串长度为 10，不足部分用 'x' 填充

    return 0;
}
```

#### 2.5 遍历字符串

cpp

```cpp


int main() {
    string s = "Hello";
    // 范围 for 循环
    for (char c : s) {
        std::cout << c << " ";
    }
    cout << std::endl;

    // 迭代器遍历
    for (auto it = s.begin(); it != s.end(); ++it) {
        cout << *it << " ";
    }
    cout << std::endl;

    return 0;
}
```

### 3. 遇到的特殊情况

#### 3.1 特殊问题 1：字符串比较

比较两个 `string` 应该使用 `==` 或 `!=` 运算符，而不是直接比较字符指针。

```cpp
#include <iostream>
#include <string>

int main() {
    string s1 = "Hello";
    string s2 = "Hello";
    if (s1 == s2) {             ！！重要
        cout << "s1 and s2 are equal." << endl;
    }

    return 0;
}
```

不能这样写：

```cpp
// 错误示例
std::string s1 = "Hello";
std::string s2 = "Hello";
if (&s1[0] == &s2[0]) { // 这是比较字符指针，不是字符串内容
    std::cout << "s1 and s2 are equal." << std::endl;
}
```

#### 3.2 特殊问题 2：字符串查找和替换

查找子串并替换时，要注意查找结果的判断。

```cpp

int main() {
    std::string s = "Hello, World!";
    size_t pos = s.find("World");
    if (pos != std::string::npos) {
        s.replace(pos, 5, "C++");
    }
    std::cout << s << std::endl;

    return 0;
}
```

不能忽略 `find` 返回 `std::string::npos` 的情况：

```cpp
// 错误示例
std::string s = "Hello, World!";
size_t pos = s.find("World");
s.replace(pos, 5, "C++"); // 若 pos 为 std::string::npos，会导致未定义行为
```

#### 3.3 特殊问题 3：与 C 风格字符串的转换

当需要将 `std::string` 转换为 C 风格字符串时，使用 `c_str()` 方法，但要注意其返回的指针指向的内存由 `std::string` 管理，不要修改该内存。

cpp

```cpp
#include <iostream>
#include <string>
#include <cstdio>

int main() {
    std::string s = "Hello";
    const char* cstr = s.c_str();
    std::printf("%s\n", cstr);

    return 0;
}
```
不要尝试修改 `c_str()` 返回的指针指向的内容：

```cpp
// 错误示例
std::string s = "Hello";
const char* cstr = s.c_str();
cstr[0] = 'J'; // 这是未定义行为，因为 cstr 指向的内存是只读的

```
***
#### 3.4 对string类型的字符串直接进行排序（新！！！！）
对单个字符串中的字符排序
```cpp
#include <iostream>
#include <string>
#include <algorithm>

using namespace std;

int main() {
    string str = "hello";
    sort(str.begin(), str.end());  // 直接在原字符串上进行排序
    cout << str << endl;           // 输出结果为 "ehllo"
    return 0;
}
```
若要实现降序排列，可添加如下比较函数：
```cpp
sort(str.begin(), str.end(), greater<char>());
```
对字符串数组或向量排序:
```cpp
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

using namespace std;

int main() {
    vector<string> words = {"banana", "apple", "cherry"};
    sort(words.begin(), words.end());  // 按字典序升序排列,这是是逐个字母进行比较
    
    for (const auto& word : words) {
        cout << word << " ";  // 输出结果是 "apple banana cherry"
    }
    return 0;
}
```
