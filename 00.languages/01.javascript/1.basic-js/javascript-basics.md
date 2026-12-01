# JavaScript and TypeScript Quick Notes

## JavaScript

JavaScript is a dynamic, weakly typed, synchronous, single-threaded, multi-paradigm programming language.

It supports:

- Functional programming
- Object-oriented programming
- Procedural programming
- Prototypal programming

JavaScript can be used for both frontend and backend development. Client-side JavaScript executes in the browser and reduces server bandwidth and response overhead.

## JavaScript Data Types

JavaScript has primitive and composite data types.

```javascript
// Primitive data types
let number = 42;
let text = "Ravi";
let isActive = true;
let empty = null;
let notAssigned; // undefined

// Composite data types
let person = {
    name: "Sumit Kumar",
    age: 25,
    mobileNumber: 989124882,
    occupation: "Software Engineer"
};

let numbers = [1, 2, 3];
```

- `Number`: Positive, negative, integer, or rational numbers.
- `Boolean`: `true` or `false`.
- `String`: Text value.
- `null`: An intentional absence of an object value.
- `undefined`: A declared variable that has not been assigned a value.
- `Objects` and `Arrays`: Composite data types.

Use `typeof` for primitive values:

```javascript
typeof 10;       // "number"
typeof "Ravi";   // "string"
typeof true;     // "boolean"
typeof null;     // "object"
typeof undefined;// "undefined"
typeof person;   // "object"
typeof function() {}; // "function"
```

To check an object's constructor:

```javascript
[1].constructor       === Array;  // true
"name".constructor    === String; // true
10.constructor        === Number; // true
```

> `typeof` cannot reliably distinguish object types, and `typeof null` returns `"object"`.

## Variables

```javascript
var name = "Ravi"; // Function/global scope
let age = 25;      // Block scope
const PI = 3.14;   // Block scope and cannot be reassigned
```

- `var` belongs to the function/global scope and is hoisted.
- `let` belongs to the block scope.
- `const` belongs to the block scope and cannot be reassigned.

```javascript
var a = 10;
{
    var a = 100;
    var b = 500;
}

console.log(a, b); // 100, 500
```

## Objects

Objects store values as key-value pairs.

```javascript
let person = {
    name: "Sumit Kumar",
    age: 25,
    mobile_number: 989124882,
    occupation: "Software Engineer"
};

delete person.name;
```

The `delete` operator removes a property and its value from an object.

## Operators

### Arithmetic Operators

```javascript
5 + 3;   // 8
10 - 4;  // 6
6 * 2;   // 12
20 / 5;  // 4
10 % 3;  // 1

let x = 5;
x++; // 6

let y = 7;
y--; // 6
```

### Comparison and Relational Operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | Equal by value | `5 == "5"` | `true` |
| `===` | Strict equal by value and type | `5 === "5"` | `false` |
| `!=` | Not equal by value | `5 != "5"` | `false` |
| `!==` | Strict not equal | `5 !== 5` | `false` |
| `>` | Greater than | `10 > 6` | `true` |
| `>=` | Greater than or equal | `10 >= 10` | `true` |
| `<` | Less than | `3 < 8` | `true` |
| `<=` | Less than or equal | `5 <= 2` | `false` |

```javascript
0 == false;           // true
0 === false;          // false
1 == "1";             // true
1 === "1";            // false
null == undefined;    // true
null === undefined;   // false
"0" == false;         // true
"0" === false;        // false
[] == [];             // false
[] === [];            // false
{} == {};             // false
{} === {};            // false
```

Strict equality requires the same type and value. Two different objects or arrays are not strictly equal unless they reference the same object.

```javascript
let obj = { name: "Ravi" };
let obj2 = obj;

obj == obj2;  // true
obj === obj2; // true
```

```javascript
let obj = { name: "Ravi" };
let obj2 = { ...obj };

obj == obj2;  // false
obj === obj2; // false
```

- `NaN == NaN` is `false`.
- `NaN == "a"` is `false`.
- `NaN == 2` is `false`.
- Positive and negative zero are equal.
- Strings are strictly equal only when their sequence, length, and characters match.
- Numbers are strictly equal only when they are numerically equal.
- Booleans are strictly equal only when both are `true` or both are `false`.

### Logical Operators

```javascript
true && false; // false
true || false; // true
!true;         // false
```

- `&&`: Logical AND
- `||`: Logical OR
- `!`: Logical NOT

## Conditional Statements

```javascript
if (condition) {
    // Code when true
}

if (condition) {
    // Code when true
} else {
    // Code when false
}

if (condition1) {
    // Code for condition 1
} else if (condition2) {
    // Code for condition 2
} else {
    // Default code
}

let result = condition1 ? "If statement" : "Else statement";
```

### Switch Case

```javascript
switch (expression) {
    case "x":
        // Code
        break;
    case "y":
        // Code
        break;
    default:
        // Default code
}
```

JavaScript switch cases can use primitive data types such as strings, booleans, and numbers.

## Loops

```javascript
for (let i = 0; i < 10; i++) {
    // Runs 10 times
}

while (condition) {
    // Runs while the condition is true
}

do {
    // Runs at least once
} while (condition);
```

## Bitwise Operators

Bitwise operators work on 32-bit numbers and compare each binary bit.

| Operator | Meaning | Example |
|---|---|---|
| `&` | AND | `1 & 1` is `1`; `1 & 0` is `0` |
| `\|` | OR | `3 \| 2` is `3` |
| `^` | XOR; same bit gives `0`, different bits give `1` | `1 ^ 0` is `1` |
| `~` | NOT; `~n = -(n + 1)` | `~5` is `-6` |
| `<<` | Left shift; adds zero bits on the right | `5 << 1` is `10` |
| `>>` | Signed right shift | `5 >> 1` is `2`; `-8 >> 2` is `-2` |
| `>>>` | Unsigned right shift | `-8 >>> 2` is `1073741822` |

```javascript
0101 << 1; // 1010
0101 >> 1; // 0010
0101 >>> 1; // 0010
```

## Mutation and Cloning

Mutation means changing the value of data.

- Primitive values are immutable.
- Objects and arrays are mutable.

```javascript
let person = {
    name: "Sumit",
    age: 25
};

person.age = 30;
```

```javascript
let original = {
    name: "Sumit",
    age: 25
};

let duplicate = original; // Reference assignment

duplicate.age = 30;
console.log(original.age); // 30
```

Reference assignment gives both variables the same object address.

### Shallow Copy

```javascript
let duplicate = { ...original };
```

```javascript
let duplicate1 = Object.assign({}, original);
```

The spread operator and `Object.assign()` create shallow copies.

### Deep Copy

```javascript
let duplicate2 = JSON.parse(JSON.stringify(original));

duplicate2.age = 30;
console.log(original.age); // 25
```

In a deep copy, changing the copied object does not affect the original object.

## Execution Context

Everything in JavaScript happens inside an execution context:

1. **Memory/Variable Environment:** Stores variables and functions.
2. **Code/Thread of Execution:** Executes code one line at a time.

JavaScript is a synchronous, single-threaded language.

When a program starts, JavaScript creates a global execution context. It performs two phases:

1. **Memory creation phase:** Memory is allocated; variables declared with `var` receive `undefined`.
2. **Code execution phase:** Code runs line by line.

When a function is called, JavaScript creates a function execution context and pushes it onto the call stack.

```javascript
var n = 10;

function square(num) {
    var ans = num * num;
    return ans;
}

var sq1 = square(10);
var sq2 = square(20);
```

During the initial memory phase:

```text
n: undefined
square: function
sq1: undefined
sq2: undefined
```

During execution:

```text
n = 10
square(10) creates a new execution context and returns 100
sq1 = 100
square(20) creates a new execution context and returns 400
sq2 = 400
```

After a function finishes, its execution context is deleted and removed from the stack.

The call stack follows **LIFO**:

- Last In, First Out
- Also called Execution Context Stack, Program Stack, Control Stack, Runtime Stack, or Machine Stack

## Lexical Environment and Scope Chain

A lexical environment consists of:

- Local memory
- The lexical environment of the parent scope

Lexical scope means variables are resolved according to their location in the source-code hierarchy.

```javascript
var b = 10;

function a() {
    var x = 10;
    console.log(b); // 10
}

a();
```

Variable lookup moves from the current scope to the parent scope and then to the global scope. This process is called **scope chaining**.

```javascript
var a = 10;

function name() {
    console.log(a); // 10
}

console.log(this.a);    // 10 in browser
console.log(window.a);  // 10 in browser
console.log(a);         // 10
```

In a browser:

- `window` represents the global browser object.
- At the global level, `this === window`.
- Variables declared outside functions belong to the global scope.

## Block Scope and Shadowing

A block is a compound statement enclosed in `{}`.

```javascript
{
    console.log("Hello World");
}

{
    console.log("You can write more than one block in JavaScript");
}
```

`let` and `const` are hoisted into a separate block-level memory space.

```javascript
var a = 100;

{
    var a = 10;
    var b = 10;
    const c = 11;
    console.log(a); // 10
}

console.log(b); // 10
console.log(a); // 10
```

Wherever `var` is declared, it belongs to the global scope irrespective of block scope.

JavaScript has three scope concepts:

- Global scope
- Script scope
- Block scope

### Illegal Shadowing

```javascript
let a = 10;

{
    var a = 11; // SyntaxError: Identifier 'a' has already been declared
}
```

## Garbage Collection

The JavaScript engine removes unused memory through its garbage collector.

## Strict Mode

Strict mode enables stricter JavaScript parsing and execution.

```javascript
"use strict";

a = 10; // Error: a is not defined
console.log(a);
```

Strict mode can be used in a script, function, class, or block.

Benefits include:

- Preventing undeclared variables
- Preventing deletion of variables
- Preventing deletion of functions
- Preventing duplicate function parameters
- Improving code quality and reducing errors

```javascript
"use strict";

let x = 10;
delete x; // Error
```

## Functions and Methods

A function written inside a class or object is called a method. A standalone function is called a function.

```javascript
function sayHello() {
    console.log("Hello");
}

let user = {
    sayHello() {
        console.log("Hello");
    }
};

sayHello();
user.sayHello();
```

In JavaScript, a function is also stored in memory and can be used like a variable.

## `require` vs `import`

### `require`

`require` is used in Node.js and follows the CommonJS module system.

```javascript
const fs = require("fs");
const myModule = require("./myModule");
```

`require` is synchronous, so it blocks execution until the module is loaded.

### `import`

`import` belongs to the ECMAScript module system and is supported by modern browsers and Node.js.

```javascript
import file from "myfile";
import fs from "fs";
```

`import` is asynchronous and does not block subsequent statements.

## URL Encoding and Decoding

```javascript
let uri = "employeeDetails?name=john&occupation=manager";

let encodedURI = encodeURI(uri);
let decodedURI = decodeURI(encodedURI);

console.log({ uri, encodedURI, decodedURI });
```

- `encodeURI()` encodes a complete URL.
- `decodeURI()` decodes an encoded URL back to its original form.
- `encodeURI()` does not encode reserved characters: `/ ? : @ & = + $ #`.
- Use `encodeURIComponent()` when reserved characters must also be encoded.

## Parsing Numbers

```javascript
parseInt("10");     // 10
parseInt("10", 10); // 10
parseInt("1010", 2);// 10
parseInt("1A", 16); // 26
```

`parseInt(string, radix)` returns an integer or `NaN`.

## TypeScript

TypeScript is a typed superset of JavaScript developed by Microsoft.

It adds:

- Static types
- Classes
- Interfaces
- Modules
- Object-oriented features
- Compile-time error detection
- Support for compiling to older JavaScript versions such as ES3 and ES5

TypeScript compiles to plain JavaScript. Angular is built using TypeScript.

```bash
npm install -g typescript
```

```typescript
function greeting(name: string): string {
    return "Hello, " + name;
}

let user = "Ravi";
console.log(greeting(user));
```

### JavaScript vs. TypeScript

| JavaScript | TypeScript |
|---|---|
| Scripting language | Typed superset of JavaScript |
| Dynamic typing | Static typing |
| No native enums | Built-in enums |
| Runs directly | Compiles to JavaScript |

## JavaScript Enums

JavaScript does not have native enums. An enum-like object can be frozen.

```javascript
var DaysEnum = Object.freeze({
    monday: 1,
    tuesday: 2,
    wednesday: 3
});
```

## Object Properties

```javascript
var newObject = { a: 1, b: 2, c: 3 };

console.log(Object.getOwnPropertyNames(newObject));

const descriptors = Object.getOwnPropertyDescriptors(newObject);
console.log(descriptors.a.writable);
```

Property descriptor attributes include:

- `value`
- `writable`
- `enumerable`
- `configurable`
- `get`
- `set`

## Obfuscation and Minification

### Obfuscation

Obfuscation makes JavaScript difficult for humans to read while keeping it executable.

```javascript
function greeting() {
    console.log("Hello, welcome to JS world");
}
// After obfuscation: unreadable, but executable
```

Obfuscation is used to:

- Reduce file size
- Hide business logic
- Prevent reverse engineering
- Improve download speed

### Minification

Minification removes spaces and comments and renames variables while preserving functionality.

Popular tools include:

- Google Closure Compiler
- UglifyJS
- jsmin
- Online minifiers

### Obfuscation vs. Encryption

| Obfuscation | Encryption |
|---|---|
| No key required | A key is required |
| Machine can still read and execute the code | Code must be decoded first |

## Form Validation

### JavaScript Validation

```javascript
function validateForm() {
    const value = document.forms["myForm"]["uname"].value;

    if (!value) {
        alert("User name cannot be empty");
        return false;
    }

    return true;
}
```

### HTML Validation

```html
<form>
    <input type="text" required>
</form>
```

Constraint validation methods include:

- `checkValidity()`
- `setCustomValidity()`

Constraint validation properties include:

- `validity`
- `validationMessage`
- `willValidate`

Validity states include:

- `valueMissing`
- `typeMismatch`
- `rangeOverflow`
- `rangeUnderflow`
- `tooLong`
- `tooShort`
- `stepMismatch`
- `badInput`
- `patternMismatch`
- `valid`

```javascript
function myOverflowFunction() {
    if (document.getElementById("age").validity.rangeOverflow) {
        alert("Age not allowed");
    }
}
```

## Browser APIs

### Modify the URL Without Reloading

```javascript
window.history.pushState("page2", "Title", "/page2.html");
```

### Read Query Parameters

```javascript
let url = new URL("http://site.com?a=1&b=2");
console.log(url.searchParams.get("b")); // "2"
```

### Thousand Separators

```javascript
(12345.678).toLocaleString();
```

### Timezone Offset

```javascript
console.log(new Date().getTimezoneOffset());
```

### Set the Cursor

```javascript
document.body.style.cursor = "wait";
```

## Namespaces

JavaScript functions with the same name overwrite earlier declarations.

```javascript
function func1() {
    console.log("First");
}

function func1() {
    console.log("Second");
}

func1(); // Second
```

Namespaces can be created with objects:

```javascript
var ns1 = {
    func: () => console.log("First")
};

var ns2 = {
    func: () => console.log("Second")
};
```

They can also be created with an IIFE:

```javascript
(function () {
    function fun() {
        console.log("First");
    }

    fun();
})();
```

Block scope can also isolate a function:

```javascript
{
    let myFunc = () => console.log("Scoped");
    myFunc();
}
```

## iframe Communication

The parent page can call a function in an iframe when same-origin restrictions allow it:

```javascript
document
    .getElementById("frame")
    .contentWindow
    .targetFunction();
```

## Loading CSS and JavaScript Dynamically

```javascript
function loadAssets(file, type) {
    const element = type === "css"
        ? document.createElement("link")
        : document.createElement("script");

    element.href = type === "css" ? file : undefined;
    element.src = type === "javascript" ? file : undefined;
    document.head.appendChild(element);
}
```

## DOM Element Selection

```javascript
document.getElementById("id");
document.getElementsByTagName("div");
document.getElementsByClassName("class-name");
```

## jQuery

jQuery is a cross-browser JavaScript library that simplifies DOM manipulation, events, and AJAX.

```javascript
$(document).ready(function () {
    alert("Welcome to jQuery");
});
```

## V8 JavaScript Engine

V8 is Google's high-performance JavaScript engine. It is used in Google Chrome and Node.js.

## Dynamic Language Example

JavaScript variables do not have a fixed data type:

```javascript
let age = 50;
age = "old";
age = true;
```

## `void` Operator

The `void` operator evaluates an expression and always returns `undefined`.

```javascript
void alert("Welcome");
```
